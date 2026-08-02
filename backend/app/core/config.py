"""Application configuration loaded from environment variables."""

import os

from dotenv import load_dotenv
from pydantic import BaseModel

# Load variables from a local .env file if present.
load_dotenv()


class Settings(BaseModel):
    """Typed settings model for predictable runtime configuration."""

    app_name: str = "NALAB OS API"
    app_env: str = "development"
    log_level: str = "INFO"
    database_url: str = "sqlite:///./nalab_os.db"


settings = Settings(
    app_name=os.getenv("APP_NAME", "NALAB OS API"),
    app_env=os.getenv("APP_ENV", "development"),
    log_level=os.getenv("LOG_LEVEL", "INFO"),
    database_url=os.getenv("DATABASE_URL", "sqlite:///./nalab_os.db"),
)
