from rbac import USERS

REQUESTS = []


def create_request(user, resource, action, until, reason, received_at):
    """권한 요청서를 만들어 REQUESTS에 넣는다."""

    if user not in USERS:
        return False, "등록되지 않은 사용자"

    if reason == "":
        return False, "이유가 없음"

    # ① until 이 received_at 과 같거나 앞서면   # ←
    if until <= received_at:

    # ② "만료 시각이 이미 지났음" 을 이유로 접수하지 않는다   # ←
        return False, "만료 시각이 이미 지났음"
    
    request_id = len(REQUESTS) + 1
    permission = f"{resource}:{action}"

    request = {
        "id": request_id,
        "user": user,
        "resource": resource,
        "action": action,
        "permission": permission,
        "until": until,
        "reason": reason,
        "requested_at": received_at,
        "status": "reviewing",
    }

    # ③ REQUESTS 리스트 끝에 request 를 추가한다   # ←
    REQUESTS.append(request)

    return True, request