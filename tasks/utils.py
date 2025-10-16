import json
from django.conf import settings
from typing import List, Dict, Optional

FILE = settings.TASKS_FILE

def _read() -> List[Dict]:
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        FILE.parent.mkdir(parents=True, exist_ok=True)
        FILE.write_text("[]", encoding="utf-8")
        return []

def _write(tasks: List[Dict]) -> None:
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def all_tasks() -> List[Dict]:
    return _read()

def next_id(tasks: List[Dict]) -> int:
    ids = [t.get("id", 0) for t in tasks if isinstance(t.get("id"), int)]
    return max(ids, default=0) + 1

def get_task(pk: int) -> Optional[Dict]:
    return next((t for t in _read() if t.get("id") == pk), None)

def save_task(data: Dict) -> Dict:
    tasks = _read()
    if data.get("id") is not None:
        for i, t in enumerate(tasks):
            if t.get("id") == data["id"]:
                tasks[i] = data
                _write(tasks)
                return data
    data["id"] = next_id(tasks)
    tasks.append(data)
    _write(tasks)
    return data

def delete_task(pk: int) -> None:
    tasks = [t for t in _read() if t.get("id") != pk]
    _write(tasks)

def replace_tasks(tasks: List[Dict]) -> None:
    _write(tasks)
