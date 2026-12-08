# 이 고정 입력은 Lab 1 Unit 3 시나리오의 회수 대상 8건입니다.
# Lab 1 Unit 3의 선택 응용에서 만든 리포트나 제외 목록은 필요하지 않습니다.


def load_to_revoke():                                            # Unit 3의 점검 결과(회수 대상)를 리턴하는 함수
    """Unit 3의 점검에서 나온 「회수 대상」 리스트(8개)를 리턴한다.
    회수 계획을 세우기 전에 회수할 권한을 준비할 때 쓴다.
    """
    to_revoke = [
        {
            "user": "junho",
            "permission": "SALES:QUERY",
            "source": "역할 finance",
            "employed": True,
            "reasons": [
                "90일 넘게 안 씀(이력 없음 포함)",
            ],
        },
        {
            "user": "dami",
            "permission": "SALES:QUERY",
            "source": "역할 sales",
            "employed": False,
            "reasons": [
                "퇴사한 계정",
            ],
        },
        {
            "user": "dami",
            "permission": "SALES:CHANGE",
            "source": "역할 sales",
            "employed": False,
            "reasons": [
                "퇴사한 계정",
                "90일 넘게 안 씀(이력 없음 포함)",
            ],
        },
        {
            "user": "seoyeon",
            "permission": "SETTLE:QUERY",
            "source": "예외 1번",
            "employed": True,
            "expires": "2026-10-22 18:00",
            "reasons": [
                "만료된 예외",
                "90일 넘게 안 씀(이력 없음 포함)",
            ],
        },
        {
            "user": "junho",
            "permission": "SALES:CHANGE",
            "source": "예외 2번",
            "employed": True,
            "expires": "2026-10-20 18:00",
            "reasons": [
                "만료된 예외",
                "90일 넘게 안 씀(이력 없음 포함)",
            ],
        },
        {
            "user": "dami",
            "permission": "SALES:QUERY",
            "source": "예외 3번",
            "employed": False,
            "expires": "2026-10-31 18:00",
            "reasons": [
                "퇴사한 계정",
            ],
        },
        {
            "user": "batch-night",
            "permission": "SALES:QUERY",
            "source": "예외 4번",
            "employed": True,
            "expires": "2026-10-23 09:00",
            "reasons": [
                "만료된 예외",
                "90일 넘게 안 씀(이력 없음 포함)",
            ],
        },
        {
            "user": "gaeun",
            "permission": "SETTLE:QUERY",
            "source": "예외 5번",
            "employed": True,
            "expires": "2026-10-22 12:00",
            "reasons": [
                "만료된 예외",
                "90일 넘게 안 씀(이력 없음 포함)",
            ],
        },
    ]
    return to_revoke                                             # 회수 대상 리스트를 리턴한다