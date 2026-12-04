"""API blueprint registration.

All v1 API routes live under the `/api/v1` prefix so future breaking changes
can be introduced cleanly under `/api/v2` without breaking existing clients.
"""

from flask import Blueprint, Flask

from app.routes.health import health_bp
from app.routes.tasks import tasks_bp


def register_blueprints(app: Flask) -> None:
    """Register versioned API blueprints on the Flask app."""
    api_v1 = Blueprint("api_v1", __name__, url_prefix="/api/v1")
    api_v1.register_blueprint(health_bp)
    api_v1.register_blueprint(tasks_bp)

    app.register_blueprint(api_v1)
