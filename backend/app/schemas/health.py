"""Response schemas for health endpoints."""

from pydantic import BaseModel


class HealthResponse(BaseModel):
    """Standard health payload used by monitoring or readiness checks."""

    status: str
    service: str
