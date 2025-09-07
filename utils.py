
from datetime import datetime

PRIORITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}

def now_iso() -> str:
    return datetime.utcnow().isoformat(timespec="seconds") + "Z"

def normalize_priority(p: str) -> str:
    p = (p or "").strip().capitalize()
    return p if p in ("High", "Medium", "Low") else "Medium"

def sort_key(task, field: str):
    if field == "priority":
        return PRIORITY_ORDER.get(task.get("priority") or "Medium", 1)
    return (task.get(field) or "")
