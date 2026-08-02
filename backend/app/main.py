"""FastAPI application entrypoint for NALAB OS."""

from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings
from app.core.logging import configure_logging

# Configure logging once at startup so all modules share the same setup.
configure_logging(settings.log_level)

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Backend base para NALAB OS.",
)

# Central router to keep endpoints modular as the project grows.
app.include_router(api_router)
