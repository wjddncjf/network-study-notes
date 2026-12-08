from datetime import datetime
from review_list import build_access_list
from review_rules import find_stale
from review_unused import load_last_used, find_unused

NOW = datetime.strptime("2026-10-29 10:00", "%Y-%m-%d %H:%M")
TIME_FORMAT = "%Y-%m-%d %H:%M"

access_list = build_access_list()
stale = find_stale(access_list, NOW)

stale_keys = []

for entry in stale:
    stale_key = entry["user"] + ":" + entry["permission"]
    stale_key = stale_key + ":" + entry["source"]
    stale_keys.append(stale_key)

not_stale = []

for entry in access_list:
    entry_text = entry["user"] + ":" + entry["permission"]
    entry_text = entry_text + ":" + entry["source"]

    if entry_text not in stale_keys:
        not_stale.append(entry)

last_used_map = load_last_used()

print("--- 단계 1: 현황 - 규칙에 안 걸린 권한", len(not_stale), "건의 안 쓴 일 수")

for entry in not_stale:
    key = entry["user"] + ":" + entry["permission"]
    used_text = last_used_map.get(key)

    if used_text is None:
        print(entry["user"], entry["permission"], "-> 사용 이력 없음")
    else:
        idle_days = (NOW - datetime.strptime(used_text, TIME_FORMAT)).days
        print(entry["user"], entry["permission"], "->", idle_days, "일째 안 씀")

unused = find_unused(not_stale, last_used_map, NOW, 90)

print("--- 단계 2: 판정 - 90일 넘게 안 쓴 후보", len(unused), "건")

for entry in unused:
    print(entry["user"], entry["permission"], "<-", entry["source"])