"""Flask application factory and startup wiring.

Why this file exists:
    Using a `create_app()` factory instead of creating a global `app` variable
    at import time makes testing easy (tests can pass `config_name="testing"`),
    prevents circular imports, and keeps configuration explicit.
"""

import logging
import os

from flask import Flask

from app.cli import register_cli_commands
from app.config import config_by_name
from app.errors import register_error_handlers
from app.extensions import cors, db, migrate
from app.routes import register_blueprints


def _configure_logging(app: Flask) -> None:
    """Configure clean application logging."""
    log_level_name = app.config.get("LOG_LEVEL", "INFO")
    log_level = getattr(logging, log_level_name, logging.INFO)

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )
    app.logger.setLevel(log_level)


def create_app(config_name: str | None = None) -> Flask:
    """Create and configure a Flask application instance."""
    resolved_config = config_name or os.getenv("FLASK_ENV", "development")
    config_class = config_by_name.get(resolved_config, config_by_name["development"])

    app = Flask(__name__)
    app.config.from_object(config_class)

    _configure_logging(app)

    # Import models so SQLAlchemy and Flask-Migrate know about all tables.
    from app import models  # noqa: F401

    # Bind Flask extensions to this app instance.
    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(
        app,
        resources={r"/api/*": {"origins": app.config["CORS_ORIGINS"]}},
        methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        allow_headers=["Content-Type", "Authorization"],
    )

    # Register API routes, JSON error handlers, and CLI helpers.
    register_blueprints(app)
    register_error_handlers(app)
    register_cli_commands(app)

    app.logger.info("TaskFlow API initialized in '%s' mode.", resolved_config)
    return app
