"""Health check endpoint for monitoring and local verification.

Why this file exists:
    Load balancers, Docker healthchecks, and beginners testing their setup
    need a quick, side-effect-free URL to confirm that Flask and the database
    are both reachable and healthy.
"""

from flask import Blueprint
from sqlalchemy import text

from app.extensions import db
from app.utils.responses import error_response, success_response

health_bp = Blueprint("health", __name__)


@health_bp.get("/health")
def health_check():
    """Verify API availability and database connectivity."""
    try:
        db.session.execute(text("SELECT 1"))
    except Exception:
        return error_response(
            message="Database connection failed.",
            code="SERVICE_UNAVAILABLE",
            status_code=503,
        )

    return success_response(
        data={"status": "healthy", "database": "connected"},
        message="TaskFlow API is running.",
        status_code=200,
    )
