def approve_request(request, approver):
    """검토 중인 요청서를 승인한다."""

    # ① request["status"] 가 "reviewing" 이 아니면  # ←
    if request["status"] != "reviewing":
    # ② "검토 중이 아님" 을 이유로 처리하지 않는다  # ←
        return False, "검토 중이 아님"
    if request["user"] == approver:
        return False, "본인 요청은 처리할 수 없음"

    request["status"] = "approved"
    request["approver"] = approver

    return True, "승인"


def reject_request(request, approver):
    """검토 중인 요청서를 반려한다."""

    if request["status"] != "reviewing":
        return False, "검토 중이 아님"

    if request["user"] == approver:
        return False, "본인 요청은 처리할 수 없음"

    request["status"] = "rejected"
    request["approver"] = approver

    return True, "반려"