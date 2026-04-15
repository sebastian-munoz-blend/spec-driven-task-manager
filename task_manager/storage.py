from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import Task


def load_tasks(path: Path) -> list[Task]:
    if not path.exists():
        return []

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []

    if not isinstance(data, list):
        return []

    tasks: list[Task] = []
    for item in data:
        if not isinstance(item, dict):
            continue
        tasks.append(
            Task(
                id=str(item.get("id", "")),
                title=str(item.get("title", "")).strip(),
                completed=bool(item.get("completed", False)),
                created_at=str(item.get("created_at", "")),
            )
        )
    return [t for t in tasks if t.id and t.title]


def save_tasks(path: Path, tasks: list[Task]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload: list[dict[str, Any]] = [
        {
            "id": t.id,
            "title": t.title,
            "completed": t.completed,
            "created_at": t.created_at,
        }
        for t in tasks
    ]
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

