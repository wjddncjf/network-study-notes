from rbac import check_permission
from exception_policy import find_exception


def evaluate_access(user, resource, action, now):
    """허용 여부와 이유를 반환한다.
    역할 권한 → 유효한 예외 → 거부 순서로 판정한다.
    """

    # 1. check_permission으로 역할 권한 판정
    is_allowed, reason = check_permission(user, resource, action)

    # 2. 역할 권한이 있으면 허용
    if is_allowed:
        return True, "역할 권한"

    # 3. 권한 없음 이외의 거부 이유면 바로 거부
    if reason != "권한 없음":
        return False, reason

    # 4. find_exception으로 유효한 예외 확인
    found, found_exception_id = find_exception(
        user, f"{resource}:{action}", now
)

    # 5. 유효한 예외가 있으면 허용
    if found:
        return True, f"예외 {found_exception_id}번"

    # 6. 예외도 없으면 거부
    return False, "권한 없음"
