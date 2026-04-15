from __future__ import annotations

from dataclasses import replace
from pathlib import Path
from uuid import uuid4

from .models import Task
from .storage import load_tasks, save_tasks


class TaskService:
    def __init__(self, json_path: Path) -> None:
        self._path = json_path

    def list(self) -> list[Task]:
        return sorted(load_tasks(self._path), key=lambda t: t.created_at, reverse=True)

    def add(self, title: str) -> list[Task]:
        title = title.strip()
        if not title:
            return self.list()
        tasks = self.list()
        tasks.insert(0, Task.new(id=uuid4().hex, title=title))
        save_tasks(self._path, tasks)
        return tasks

    def set_completed(self, task_id: str, completed: bool) -> list[Task]:
        tasks = self.list()
        updated: list[Task] = [
            replace(t, completed=completed) if t.id == task_id else t for t in tasks
        ]
        save_tasks(self._path, updated)
        return updated

    def delete(self, task_id: str) -> list[Task]:
        tasks = self.list()
        kept = [t for t in tasks if t.id != task_id]
        save_tasks(self._path, kept)
        return kept

