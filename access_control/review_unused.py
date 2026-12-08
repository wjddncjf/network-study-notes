from datetime import datetime
from config_loader import load_json
from exception_policy import TIME_FORMAT


def load_last_used():
    """사용자:권한을 키로, 마지막 사용 시각을 값으로 하는 딕셔너리를 리턴한다."""
    last_used_map = {}

    for log in load_json("config/access_log.json", []):
        user = log["user"]
        permission = log["permission"]
        key = f"{user}:{permission}"
        last_used_map[key] = log["last_used"]

    return last_used_map


def make_unused(entry, used_text):
    """권한 한 개를 복사해 last_used 키를 더한다."""
    unused_entry = entry.copy()
    unused_entry["last_used"] = used_text
    return unused_entry


def days_since(used_text, now):
    """마지막 사용 시각부터 지금까지 안 쓴 일 수를 리턴한다."""
    used_at = datetime.strptime(used_text, TIME_FORMAT)
    return (now - used_at).days


def find_unused(access_list, last_used_map, now, limit_days):
    """마지막 사용이 limit_days 일보다 오래됐거나 이력이 없는 권한을 리턴한다."""
    unused = []

    for entry in access_list:
        user = entry["user"]
        permission = entry["permission"]
        key = f"{user}:{permission}"

        # ① last_used_map 에서 key 로 마지막 사용 시각을 꺼내 used_text 에 담는다   # ←
        used_text = last_used_map.get(key)

        if used_text is None:
            unused_entry = make_unused(entry, None)
            unused.append(unused_entry)

        # ② 아니고(elif), days_since(used_text, now) 가 limit_days 보다 크면   # ←
        elif days_since(used_text, now) > limit_days:
            unused_entry = make_unused(entry, used_text)
            unused.append(unused_entry)

    return unused