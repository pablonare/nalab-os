"""Smoke tests for API availability."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint() -> None:
    """Root endpoint should answer with a service-ready message."""

    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "NALAB OS API is running"}


def test_health_endpoint() -> None:
    """Health endpoint should return service metadata."""

    response = client.get("/api/v1/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert "service" in payload
    assert "environment" in payload
