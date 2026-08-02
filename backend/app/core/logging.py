"""Central logging configuration."""

import logging


def configure_logging(level: str) -> None:
    """Set a consistent root logging format for the whole backend."""
    logging.basicConfig(
        level=level.upper(),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
