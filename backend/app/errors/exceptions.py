"""Custom application exceptions for clean error handling.

Why this file exists:
    Instead of returning HTTP responses directly from service functions,
    services raise domain-specific exceptions (like `ResourceNotFoundError`).
    Centralized Flask error handlers catch them and convert them to JSON.
    This keeps business logic decoupled from HTTP transport details.
"""


class AppError(Exception):
    """Base exception for expected application errors."""

    def __init__(
        self,
        message: str,
        status_code: int = 400,
        code: str = "APP_ERROR",
        details: dict | list | None = None,
    ):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.code = code
        self.details = details


class ResourceNotFoundError(AppError):
    """Raised when a requested database record does not exist (HTTP 404)."""

    def __init__(self, message: str = "Requested resource was not found"):
        super().__init__(message=message, status_code=404, code="NOT_FOUND")


class ValidationFailedError(AppError):
    """Raised when request data fails validation rules (HTTP 400)."""

    def __init__(self, message: str = "Validation failed", details: dict | list | None = None):
        super().__init__(
            message=message,
            status_code=400,
            code="VALIDATION_ERROR",
            details=details,
        )
