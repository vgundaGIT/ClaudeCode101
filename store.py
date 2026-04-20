from datetime import datetime
from typing import Optional

from models import Task


class TaskStore:
    """In-memory store for tasks."""

    def __init__(self) -> None:
        """Initialize an empty task store."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def get_all(self) -> list[Task]:
        """Return all stored tasks."""
        return list(self._tasks.values())

    def get(self, task_id: int) -> Optional[Task]:
        """Return a task by ID, or None if not found."""
        return self._tasks.get(task_id)

    def create(self, title: str) -> Task:
        """Create and store a new task, returning it."""
        task = Task(id=self._next_id, title=title, created_at=datetime.utcnow())
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def update(self, task_id: int, completed: bool) -> Optional[Task]:
        """Update a task's completed status. Returns the task, or None if not found."""
        task = self._tasks.get(task_id)
        if task is None:
            return None
        self._tasks[task_id] = task.model_copy(update={"completed": completed})
        return self._tasks[task_id]

    def delete(self, task_id: int) -> bool:
        """Delete a task by ID. Returns True if deleted, False if not found."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False


task_store = TaskStore()
