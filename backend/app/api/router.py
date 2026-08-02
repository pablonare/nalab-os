"""Main API router composition."""

from fastapi import APIRouter

from app.schemas.health import HealthResponse
from app.services.health_service import build_health_response

api_router = APIRouter()


@api_router.get("/health", response_model=HealthResponse, tags=["Health"])
def health_check() -> HealthResponse:
    """Simple liveness endpoint for local verification and monitoring."""
    return build_health_response()
