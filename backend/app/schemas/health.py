"""Schema definitions for health endpoints."""

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Simple API health payload."""

    status: str
    service: str
    environment: str
