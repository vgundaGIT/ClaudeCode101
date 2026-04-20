from fastapi import APIRouter, HTTPException

from models import Task, TaskCreate, TaskUpdate
from store import task_store

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=list[Task])
def list_tasks() -> list[Task]:
    """Return all tasks."""
    return task_store.get_all()


@router.post("/", response_model=Task, status_code=201)
def create_task(body: TaskCreate) -> Task:
    """Create a new task with the given title."""
    if not body.title.strip():
        raise HTTPException(status_code=422, detail="Title cannot be empty")
    return task_store.create(body.title.strip())


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    """Return a single task by ID."""
    task = task_store.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, body: TaskUpdate) -> Task:
    """Update a task's completed status."""
    task = task_store.update(task_id, body.completed)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int) -> None:
    """Delete a task by ID."""
    if not task_store.delete(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
