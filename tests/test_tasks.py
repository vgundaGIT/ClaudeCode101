from fastapi.testclient import TestClient


# ---------------------------------------------------------------------------
# GET /tasks/
# ---------------------------------------------------------------------------

def test_list_tasks_empty(client: TestClient):
    """Returns an empty list when no tasks exist."""
    response = client.get("/tasks/")
    assert response.status_code == 200
    assert response.json() == []


def test_list_tasks_returns_all(client: TestClient):
    """Returns all created tasks."""
    client.post("/tasks/", json={"title": "Task A"})
    client.post("/tasks/", json={"title": "Task B"})

    response = client.get("/tasks/")
    assert response.status_code == 200
    titles = [t["title"] for t in response.json()]
    assert titles == ["Task A", "Task B"]


# ---------------------------------------------------------------------------
# POST /tasks/
# ---------------------------------------------------------------------------

def test_create_task_success(client: TestClient):
    """Creates a task and returns 201 with correct fields."""
    response = client.post("/tasks/", json={"title": "Write tests"})
    assert response.status_code == 201

    body = response.json()
    assert body["id"] == 1
    assert body["title"] == "Write tests"
    assert body["completed"] is False
    assert "created_at" in body


def test_create_task_ids_increment(client: TestClient):
    """Each new task gets a unique, incrementing ID."""
    first = client.post("/tasks/", json={"title": "First"}).json()
    second = client.post("/tasks/", json={"title": "Second"}).json()
    assert second["id"] == first["id"] + 1


def test_create_task_strips_whitespace(client: TestClient):
    """Leading/trailing whitespace is stripped from the title."""
    response = client.post("/tasks/", json={"title": "  Clean me  "})
    assert response.json()["title"] == "Clean me"


def test_create_task_empty_title(client: TestClient):
    """Rejects an empty title with 422."""
    response = client.post("/tasks/", json={"title": ""})
    assert response.status_code == 422


def test_create_task_whitespace_only_title(client: TestClient):
    """Rejects a whitespace-only title with 422."""
    response = client.post("/tasks/", json={"title": "   "})
    assert response.status_code == 422


def test_create_task_missing_title(client: TestClient):
    """Rejects a request body missing the title field with 422."""
    response = client.post("/tasks/", json={})
    assert response.status_code == 422


# ---------------------------------------------------------------------------
# GET /tasks/{id}
# ---------------------------------------------------------------------------

def test_get_task_found(client: TestClient, created_task: dict):
    """Returns the correct task when it exists."""
    task_id = created_task["id"]
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json() == created_task


def test_get_task_not_found(client: TestClient):
    """Returns 404 when the task does not exist."""
    response = client.get("/tasks/999")
    assert response.status_code == 404


# ---------------------------------------------------------------------------
# PUT /tasks/{id}
# ---------------------------------------------------------------------------

def test_update_task_mark_completed(client: TestClient, created_task: dict):
    """Marks a task as completed and returns the updated task."""
    task_id = created_task["id"]
    response = client.put(f"/tasks/{task_id}", json={"completed": True})
    assert response.status_code == 200

    body = response.json()
    assert body["completed"] is True
    assert body["id"] == task_id
    assert body["title"] == created_task["title"]


def test_update_task_mark_incomplete(client: TestClient, created_task: dict):
    """Can toggle a task back to incomplete."""
    task_id = created_task["id"]
    client.put(f"/tasks/{task_id}", json={"completed": True})

    response = client.put(f"/tasks/{task_id}", json={"completed": False})
    assert response.status_code == 200
    assert response.json()["completed"] is False


def test_update_task_not_found(client: TestClient):
    """Returns 404 when updating a task that does not exist."""
    response = client.put("/tasks/999", json={"completed": True})
    assert response.status_code == 404


def test_update_task_reflected_in_get(client: TestClient, created_task: dict):
    """The updated state is persisted and visible via GET."""
    task_id = created_task["id"]
    client.put(f"/tasks/{task_id}", json={"completed": True})

    response = client.get(f"/tasks/{task_id}")
    assert response.json()["completed"] is True


# ---------------------------------------------------------------------------
# DELETE /tasks/{id}
# ---------------------------------------------------------------------------

def test_delete_task_success(client: TestClient, created_task: dict):
    """Deletes a task and returns 204 with no body."""
    task_id = created_task["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204
    assert response.content == b""


def test_delete_task_not_found(client: TestClient):
    """Returns 404 when deleting a task that does not exist."""
    response = client.delete("/tasks/999")
    assert response.status_code == 404


def test_delete_task_removes_from_store(client: TestClient, created_task: dict):
    """Task is gone from GET /tasks/ and GET /tasks/{id} after deletion."""
    task_id = created_task["id"]
    client.delete(f"/tasks/{task_id}")

    assert client.get(f"/tasks/{task_id}").status_code == 404
    assert client.get("/tasks/").json() == []
