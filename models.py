from datetime import datetime
from pydantic import BaseModel


class Task(BaseModel):
    """A task in the task manager."""

    id: int
    title: str
    completed: bool = False
    created_at: datetime


class TaskCreate(BaseModel):
    """Input model for creating a task."""

    title: str


class TaskUpdate(BaseModel):
    """Input model for updating a task's completed status."""

    completed: bool
