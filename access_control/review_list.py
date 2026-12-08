from rbac import USERS, ROLES
from exception_policy import EXCEPTIONS


def role_entries(user, info):
    """사용자 한 명이 역할로 받은 권한을 리스트로 리턴한다."""
    role = info["role"]
    entries = []

    for permission in ROLES.get(role, []):
        entry = {
            "user": user,
            "permission": permission,
            "source": f"역할 {role}",
            "employed": info["employed"],
        }
        entries.append(entry)

    return entries


def build_access_list():
    """부여된 권한을 사용자별 · 권한별 리스트로 모은다."""
    access_list = []

    for user, info in USERS.items():
        role_list = role_entries(user, info)

        # ① access_list 와 role_list 를 + 로 이은 리스트를 access_list 에 다시 담는다   # ←
        access_list = access_list + role_list

    for exception in EXCEPTIONS:
        user = exception["user"]
        user_info = USERS[user]
        exception_id = exception["id"]
        source_text = f"예외 {exception_id}번"

        entry = {
            "user": user,
            "permission": exception["permission"],
            "source": source_text,
            "employed": user_info["employed"],
        }

        entry["expires"] = exception["expires"]

        # ② access_list 에 entry 를 추가한다 (.append)   # ←
        access_list.append(entry)
        
    return access_list