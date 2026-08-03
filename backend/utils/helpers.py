"""
utils/helpers.py

Funciones auxiliares genéricas usadas por distintos módulos del proyecto.
"""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse

from config.settings import settings


def normalize_url(url: str) -> str:
    """
    Asegura que la URL tenga un esquema (http/https).
    Si el usuario escribe "example.com" se asume "https://example.com".
    """
    url = url.strip()
    if not url:
        raise ValueError("La URL no puede estar vacía.")

    if not re.match(r"^https?://", url, re.IGNORECASE):
        url = f"https://{url}"

    parsed = urlparse(url)
    if not parsed.netloc:
        raise ValueError(f"La URL '{url}' no es válida.")

    return url


def slugify(url: str) -> str:
    """
    Convierte una URL en un nombre de archivo seguro.
    Ej: https://example.com/blog -> example_com_blog
    """
    parsed = urlparse(url)
    raw = f"{parsed.netloc}{parsed.path}"
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", raw).strip("_").lower()
    return slug or "site"


def ensure_dir(path: Path) -> Path:
    """Crea el directorio si no existe y lo devuelve."""
    path.mkdir(parents=True, exist_ok=True)
    return path


def strip_markdown_links(text: str) -> str:
    """
    Convierte enlaces markdown '[texto](url)' en texto plano 'texto (url)'.
    Las descripciones de las auditorías de Lighthouse suelen venir en markdown.
    """
    if not text:
        return ""
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)


def grade_from_score(score: float) -> str:
    """Convierte un score 0-100 en una calificación de letra (A-F)."""
    for threshold, grade in settings.GRADE_THRESHOLDS:
        if score >= threshold:
            return grade
    return settings.DEFAULT_GRADE
