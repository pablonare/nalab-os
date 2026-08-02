"""FastAPI application entrypoint."""

import logging

from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import get_settings
from app.core.logging_config import configure_logging
from app.database.base import Base
from app.database.session import engine

configure_logging()
logger = logging.getLogger(__name__)
settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    debug=settings.debug,
    docs_url="/docs",
    redoc_url="/redoc",
)


@app.on_event("startup")
def on_startup() -> None:
    """Initialize resources that must exist before serving requests."""

    Base.metadata.create_all(bind=engine)
    logger.info("Application started in %s environment", settings.environment)


@app.get("/", tags=["root"])
def root():
    return {
        "application": "NALAB OS",
        "version": "0.1.0",
        "status": "running"
    }


app.include_router(api_router, prefix="/api/v1")
