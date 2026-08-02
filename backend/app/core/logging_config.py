"""Logging configuration helpers."""

import logging

from app.core.config import get_settings


def configure_logging() -> None:
    """Configure root logger once using environment-driven log level."""

    settings = get_settings()
    level_name = settings.log_level.upper()
    level = getattr(logging, level_name, logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
