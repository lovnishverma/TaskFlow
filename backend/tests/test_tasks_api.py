"""API integration tests for /api/v1/tasks endpoints."""


def test_list_tasks_empty(client):
    """GET /api/v1/tasks should return an empty list and valid pagination metadata."""
    response = client.get("/api/v1/tasks")
    payload = response.get_json()

    assert response.status_code == 200
    assert payload["success"] is True
    assert payload["data"] == []
    assert payload["meta"]["pagination"]["total"] == 0
    assert payload["meta"]["pagination"]["page"] == 1


def test_create_task_success(client):
    """POST /api/v1/tasks creates a task and returns 201 Created."""
    response = client.post(
        "/api/v1/tasks",
        json={
            "title": "  Learn Flask REST APIs  ",
            "description": "Practice CRUD endpoints",
            "priority": "high",
            "due_date": "2027-01-15",
        },
    )
    payload = response.get_json()

    assert response.status_code == 201
    assert payload["success"] is True
    assert payload["data"]["title"] == "Learn Flask REST APIs"
    assert payload["data"]["status"] == "pending"
    assert payload["data"]["priority"] == "high"
    assert payload["data"]["due_date"] == "2027-01-15"
    assert payload["data"]["id"] is not None


def test_create_task_validation_errors(client):
    """POST /api/v1/tasks rejects blank titles and invalid enum values with 400."""
    response = client.post(
        "/api/v1/tasks",
        json={"title": "   ", "priority": "urgent", "status": "unknown"},
    )
    payload = response.get_json()

    assert response.status_code == 400
    assert payload["success"] is False
    assert payload["error"]["code"] == "VALIDATION_ERROR"
    assert "title" in payload["error"]["details"]
    assert "priority" in payload["error"]["details"]
    assert "status" in payload["error"]["details"]


def test_get_single_task_and_not_found(client, sample_tasks):
    """GET /api/v1/tasks/<id> returns the task or 404 when missing."""
    task_id = sample_tasks[0].id

    ok_response = client.get(f"/api/v1/tasks/{task_id}")
    assert ok_response.status_code == 200
    assert ok_response.get_json()["data"]["title"] == "Write API documentation"

    missing_response = client.get("/api/v1/tasks/99999")
    assert missing_response.status_code == 404
    assert missing_response.get_json()["error"]["code"] == "NOT_FOUND"


def test_put_replaces_task(client, sample_tasks):
    """PUT /api/v1/tasks/<id> performs a full update and returns 200 OK."""
    task_id = sample_tasks[0].id
    response = client.put(
        f"/api/v1/tasks/{task_id}",
        json={
            "title": "Updated documentation task",
            "description": "Added curl examples",
            "status": "completed",
            "priority": "low",
            "due_date": None,
        },
    )
    payload = response.get_json()

    assert response.status_code == 200
    assert payload["data"]["title"] == "Updated documentation task"
    assert payload["data"]["status"] == "completed"
    assert payload["data"]["priority"] == "low"
    assert payload["data"]["due_date"] is None


def test_patch_updates_partial_fields(client, sample_tasks):
    """PATCH /api/v1/tasks/<id> updates only provided fields."""
    task_id = sample_tasks[1].id
    response = client.patch(
        f"/api/v1/tasks/{task_id}",
        json={"status": "completed"},
    )
    payload = response.get_json()

    assert response.status_code == 200
    assert payload["data"]["status"] == "completed"
    assert payload["data"]["title"] == "Build Vue TaskCard component"


def test_patch_empty_body_returns_400(client, sample_tasks):
    """PATCH /api/v1/tasks/<id> with {} returns a clear 400 validation error."""
    task_id = sample_tasks[0].id
    response = client.patch(f"/api/v1/tasks/{task_id}", json={})

    assert response.status_code == 400
    assert response.get_json()["error"]["code"] == "VALIDATION_ERROR"


def test_delete_task(client, sample_tasks):
    """DELETE /api/v1/tasks/<id> returns 204 and removes the record from DB."""
    task_id = sample_tasks[0].id
    delete_response = client.delete(f"/api/v1/tasks/{task_id}")
    assert delete_response.status_code == 204
    assert delete_response.data == b""

    follow_up = client.get(f"/api/v1/tasks/{task_id}")
    assert follow_up.status_code == 404


def test_filter_search_sort_and_pagination(client, sample_tasks):
    """GET /api/v1/tasks supports status, priority, search, sort_by, and pagination."""
    # Filter by status=pending and priority=high
    filtered = client.get("/api/v1/tasks?status=pending&priority=high")
    assert filtered.status_code == 200
    assert len(filtered.get_json()["data"]) == 1
    assert filtered.get_json()["data"][0]["title"] == "Write API documentation"

    # Case-insensitive title search
    searched = client.get("/api/v1/tasks?search=vue")
    assert searched.status_code == 200
    assert len(searched.get_json()["data"]) == 1
    assert searched.get_json()["data"][0]["title"] == "Build Vue TaskCard component"

    # Sort by priority descending (high -> medium -> low)
    sorted_resp = client.get("/api/v1/tasks?sort_by=priority&order=desc")
    priorities = [t["priority"] for t in sorted_resp.get_json()["data"]]
    assert priorities == ["high", "medium", "low"]

    # Pagination page=2, per_page=2
    paged = client.get("/api/v1/tasks?page=2&per_page=2")
    paged_json = paged.get_json()
    assert len(paged_json["data"]) == 1
    assert paged_json["meta"]["pagination"]["total"] == 3
    assert paged_json["meta"]["pagination"]["pages"] == 2
    assert paged_json["meta"]["pagination"]["has_prev"] is True
    assert paged_json["meta"]["pagination"]["has_next"] is False


def test_get_task_stats(client, sample_tasks):
    """GET /api/v1/tasks/stats returns accurate aggregate statistics."""
    response = client.get("/api/v1/tasks/stats")
    payload = response.get_json()

    assert response.status_code == 200
    stats = payload["data"]
    assert stats["total"] == 3
    assert stats["pending"] == 2
    assert stats["completed"] == 1
    assert stats["overdue"] == 1
    assert stats["due_today"] == 1
    assert stats["by_priority"] == {"high": 1, "medium": 1, "low": 1}
