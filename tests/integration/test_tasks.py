import pytest
from fastapi.testclient import TestClient

from app.database import engine
from app.main import app


@pytest.fixture
def client():
    if engine.url.database != "taskdb_test":
        pytest.fail("Integration tests require taskdb_test")

    with TestClient(app) as test_client:
        yield test_client


def test_health_endpoints(client):
    assert client.get("/health/live").status_code == 200
    assert client.get("/health/ready").status_code == 200


def test_task_lifecycle(client):
    response = client.post(
        "/api/v1/tasks",
        json={"title": "Integration test", "priority": "high"},
    )

    assert response.status_code == 201
    task_id = response.json()["id"]

    try:
        response = client.get(f"/api/v1/tasks/{task_id}")
        assert response.status_code == 200

        response = client.get("/api/v1/tasks")
        assert response.status_code == 200

        response = client.patch(
            f"/api/v1/tasks/{task_id}",
            json={"status": "completed"},
        )

        assert response.status_code == 200
        assert response.json()["status"] == "completed"

    finally:
        response = client.delete(f"/api/v1/tasks/{task_id}")
        assert response.status_code == 204

    response = client.get(f"/api/v1/tasks/{task_id}")
    assert response.status_code == 404


def test_invalid_task(client):
    response = client.post(
        "/api/v1/tasks",
        json={"title": ""},
    )

    assert response.status_code == 422
