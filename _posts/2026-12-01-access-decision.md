---
layout: post
title: "권한표에 없는 작업을 요청하면 어떤 판정을 내려야 하나요?"
date: 2026-12-01
lab: 1
unit: 1
---

## 문제

## 선택과 이유

## 검증 결과

- 사용자: seoyeon
- 역할: sales
- 요청: SETTLE:QUERY
- 매트릭스 판정: 거부
- 이유: sales 역할에 정산 조회 권한이 없음.

### 코드 확인 근거

- [rbac.py - 역할별 권한 확인](https://github.com/wjddncjf/security-agent-toolkit/blob/main/access_control/rbac.py)
- [policy.py - 접근 허용 및 거부 판정](https://github.com/wjddncjf/security-agent-toolkit/blob/main/access_control/policy.py)
- [exception_policy.py - 예외 권한 및 만료 여부 확인](https://github.com/wjddncjf/security-agent-toolkit/blob/main/access_control/exception_policy.py)

## 결론

같은 회사의 직원이라도 담당하는 업무와 역할에 따라 접근할 수 있는 자원과 수행할 수 있는 행위가 달라진다. 또한 역할에 필요한 권한이 있더라도 계정이 비활성화되어 있으면 접근할 수 없으며, 예외 권한도 유효기간을 확인해야 한다.

이번 실습을 통해 접근통제는 단순히 사용자를 구분하는 것이 아니라, 계정 상태와 역할별 권한, 예외 조건을 종합적으로 확인하는 과정이라는 것을 알게 되었다.

## AI 활용 및 직접 검증

AI의 도움을 받아 실습의 판단 근거를 정리하고 블로그 초안의 문장을 다듬었다. 접근 요청의 허용 및 거부 결과와 퇴사자 계정, 만료된 예외 권한의 처리 결과는 Python 코드를 직접 실행하여 확인했다.   