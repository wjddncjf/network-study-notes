import json

with open("config/roles.json", encoding="utf-8") as roles_file:
    ROLES = json.load(roles_file)

with open("config/users.json", encoding="utf-8") as users_file:
    USERS = json.load(users_file)


def check_permission(user, resource, action):
    """요청을 허용할지 (허용 여부, 이유)로 리턴한다.
    허용 리스트에 없으면 모두 거부한다.
    """

    if user not in USERS:
        return False, "등록되지 않은 사용자"

    # [2]-1. 재직 중이 아니면 "퇴사한 계정"으로 거부한다.

    if not USERS[user]["employed"]:
        return False, "퇴사한 계정"

    # [3]-1. 사용자의 역할을 role 변수에 담는다.
    role = USERS[user]["role"]

    # [3]-2. 역할이 ROLES에 없으면 "역할이 없음"으로 거부한다.
    if role not in ROLES:
        return False, "역할이 없음"

    # [4]-1. resource와 action을 "자원:행위"로 합친다.
    permission = f"{resource}:{action}"

     # [4]-2. 권한이 목록에 없으면 "권한 없음"으로 거부한다.
    if permission not in ROLES[role]:
        return False, "권한 없음"


    return True, "허용"
