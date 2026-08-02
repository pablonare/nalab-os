"""Service helpers for health endpoints."""

from app.schemas.health import HealthResponse


def build_health_response() -> HealthResponse:
    """Build a deterministic health response payload."""
    return HealthResponse(status="ok", service="nalab-os-backend")
