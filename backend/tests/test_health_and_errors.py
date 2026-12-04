"""Tests for health checks, malformed JSON, and centralized error handlers."""


def test_health_check_endpoint(client):
    """GET /api/v1/health confirms the API and DB are healthy."""
    response = client.get("/api/v1/health")
    payload = response.get_json()

    assert response.status_code == 200
    assert payload["success"] is True
    assert payload["data"]["status"] == "healthy"
    assert payload["data"]["database"] == "connected"


def test_unknown_route_returns_json_404(client):
    """Unknown API routes return JSON 404 rather than Flask's HTML error page."""
    response = client.get("/api/v1/does-not-exist")
    payload = response.get_json()

    assert response.status_code == 404
    assert payload["success"] is False
    assert payload["error"]["code"] == "NOT_FOUND"


def test_malformed_json_body_returns_400(client):
    """Sending non-JSON text to POST /api/v1/tasks returns a clean 400 error."""
    response = client.post(
        "/api/v1/tasks",
        data="not valid json",
        content_type="application/json",
    )
    payload = response.get_json()

    assert response.status_code == 400
    assert payload["success"] is False
    assert payload["error"]["code"] == "VALIDATION_ERROR"


def test_cors_headers_present_for_allowed_origin(client):
    """Requests from localhost:5173 receive CORS Access-Control-Allow-Origin."""
    response = client.get(
        "/api/v1/health",
        headers={"Origin": "http://localhost:5173"},
    )
    assert response.status_code == 200
    assert response.headers.get("Access-Control-Allow-Origin") == "http://localhost:5173"
