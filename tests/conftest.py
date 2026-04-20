import pytest
from fastapi.testclient import TestClient

from main import app
from store import task_store


@pytest.fixture(autouse=True)
def reset_store():
    """Reset the task store to a clean state before each test."""
    task_store._tasks.clear()
    task_store._next_id = 1
    yield


@pytest.fixture
def client() -> TestClient:
    """Return a TestClient for the app."""
    return TestClient(app)


@pytest.fixture
def created_task(client: TestClient) -> dict:
    """Create a single task and return its response body."""
    response = client.post("/tasks/", json={"title": "Buy milk"})
    return response.json()
