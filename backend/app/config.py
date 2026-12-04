"""Environment-based application configuration classes.

Why this file exists:
    An application needs different settings depending on where it runs:
    - Development: debug logging, local SQLite file, relaxed local CORS.
    - Testing: fast in-memory SQLite database so tests never touch real data.
    - Production: strict secret key enforcement, PostgreSQL, controlled CORS.

    Keeping settings in classes powered by environment variables avoids
    hardcoding secrets or URLs in source code.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load variables from backend/.env if the file exists (ignored by Git).
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def _normalize_database_url(url: str | None) -> str:
    """Normalize database URLs for SQLAlchemy 2.x compatibility.

    Some cloud providers still export URLs starting with `postgres://`,
    whereas SQLAlchemy 2.x requires `postgresql://`.
    """
    if not url:
        return "sqlite:///taskflow_dev.db"
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql://", 1)
    return url


def _parse_cors_origins(raw_origins: str | None) -> list[str]:
    """Parse a comma-separated CORS_ORIGINS string into a clean list."""
    if not raw_origins:
        return ["http://localhost:5173", "http://127.0.0.1:5173"]
    return [origin.strip() for origin in raw_origins.split(",") if origin.strip()]


class BaseConfig:
    """Shared settings inherited by all environment configurations."""

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-insecure-secret-key")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = _normalize_database_url(os.getenv("DATABASE_URL"))
    CORS_ORIGINS = _parse_cors_origins(os.getenv("CORS_ORIGINS"))
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

    # Keep JSON responses human-readable in development and preserve field order.
    JSON_SORT_KEYS = False

    # Pagination defaults
    DEFAULT_PAGE_SIZE = 10
    MAX_PAGE_SIZE = 100


class DevelopmentConfig(BaseConfig):
    """Configuration for local development."""

    DEBUG = True


class TestingConfig(BaseConfig):
    """Configuration for automated pytest runs.

    Uses an in-memory SQLite database so every test run starts clean and fast.
    """

    TESTING = True
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    LOG_LEVEL = "WARNING"


class ProductionConfig(BaseConfig):
    """Configuration for production deployments."""

    DEBUG = False
    TESTING = False


config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
