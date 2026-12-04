"""Centralized Flask error handlers.

Why this file exists:
    By default, Flask returns HTML error pages on 404 or 500 errors.
    A REST API consumed by Vue.js must ALWAYS return JSON—even when a route
    does not exist or an unexpected error occurs—and must never leak Python
    stack traces or database details to clients.
"""

import logging

from flask import Flask
from marshmallow import ValidationError
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.exceptions import HTTPException

from app.errors.exceptions import AppError
from app.utils.responses import error_response

logger = logging.getLogger(__name__)


def register_error_handlers(app: Flask) -> None:
    """Attach JSON error handlers to the Flask application."""

    @app.errorhandler(AppError)
    def handle_app_error(err: AppError):
        return error_response(
            message=err.message,
            code=err.code,
            status_code=err.status_code,
            details=err.details,
        )

    @app.errorhandler(ValidationError)
    def handle_marshmallow_validation_error(err: ValidationError):
        return error_response(
            message="Invalid input data. Please check the highlighted fields.",
            code="VALIDATION_ERROR",
            status_code=400,
            details=err.messages,
        )

    @app.errorhandler(HTTPException)
    def handle_http_exception(err: HTTPException):
        code_map = {
            400: "BAD_REQUEST",
            404: "NOT_FOUND",
            405: "METHOD_NOT_ALLOWED",
            415: "UNSUPPORTED_MEDIA_TYPE",
        }
        status_code = err.code or 500
        return error_response(
            message=err.description or "HTTP error occurred",
            code=code_map.get(status_code, "HTTP_ERROR"),
            status_code=status_code,
        )

    @app.errorhandler(SQLAlchemyError)
    def handle_sqlalchemy_error(err: SQLAlchemyError):
        # Log the full error internally for developers, return a safe generic message.
        logger.exception("Database error encountered: %s", err)
        return error_response(
            message="A database error occurred while processing your request.",
            code="DATABASE_ERROR",
            status_code=500,
        )

    @app.errorhandler(Exception)
    def handle_unexpected_error(err: Exception):
        logger.exception("Unhandled server exception: %s", err)
        return error_response(
            message="An unexpected internal server error occurred.",
            code="INTERNAL_SERVER_ERROR",
            status_code=500,
        )
