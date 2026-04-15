from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class Task:
    id: str
    title: str
    completed: bool
    created_at: str

    @staticmethod
    def new(id: str, title: str) -> "Task":
        now = datetime.now(timezone.utc).isoformat()
        return Task(id=id, title=title, completed=False, created_at=now)

