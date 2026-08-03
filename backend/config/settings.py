"""
config/settings.py

Configuración centralizada de NALAB OS CLI.
Carga variables de entorno desde .env (python-dotenv) y expone
constantes usadas por el resto de módulos. Reemplaza a
app/core/config.py (que dependía de pydantic-settings / FastAPI).
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Final, List

from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Contenedor de configuración global de la aplicación."""

    # --- Identidad de la app ---
    APP_NAME: Final[str] = os.getenv("APP_NAME", "NALAB OS")
    LOG_LEVEL: Final[str] = os.getenv("LOG_LEVEL", "INFO")

    # --- Google PageSpeed Insights ---
    PAGESPEED_API_KEY: Final[str | None] = os.getenv("PAGESPEED_API_KEY")
    PAGESPEED_API_URL: Final[str] = os.getenv(
        "PAGESPEED_API_URL",
        "https://www.googleapis.com/pagespeedonline/v5/runPagespeed",
    )
    REQUEST_TIMEOUT: Final[int] = int(os.getenv("REQUEST_TIMEOUT", "60"))

    DEFAULT_STRATEGY: Final[str] = os.getenv("DEFAULT_STRATEGY", "mobile")
    VALID_STRATEGIES: Final[List[str]] = ["mobile", "desktop"]

    CATEGORIES: Final[List[str]] = [
        "performance",
        "accessibility",
        "best-practices",
        "seo",
    ]

    # --- Umbrales para clasificar hallazgos (issues) ---
    HIGH_IMPACT_THRESHOLD: Final[float] = 0.5
    MEDIUM_IMPACT_THRESHOLD: Final[float] = 0.9

    # --- Umbrales de calificación (grade) sobre el score 0-100 ---
    GRADE_THRESHOLDS: Final[List[tuple[int, str]]] = [
        (90, "A"),
        (80, "B"),
        (70, "C"),
        (60, "D"),
    ]
    DEFAULT_GRADE: Final[str] = "F"

    # --- Salidas ---
    REPORTS_DIR: Final[Path] = Path(os.getenv("REPORTS_DIR", "reports"))

    # --- Scanner (fetch de HTML con Playwright) ---
    FETCH_TIMEOUT_MS: Final[int] = int(os.getenv("FETCH_TIMEOUT_MS", "60000"))


settings = Settings()
