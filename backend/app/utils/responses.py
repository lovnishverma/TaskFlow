"""Standardized JSON response helpers.

Why this file exists:
    Consistent API responses make frontend code dramatically simpler.
    Every successful response follows the same envelope:
        {"success": true, "data": ..., "message": "...", "meta": ...}
    And every error response follows:
        {"success": false, "error": {"code": "...", "message": "...", "details": ...}}
"""

from flask import jsonify


def success_response(
    data=None, message: str | None = None, status_code: int = 200, meta: dict | None = None
):
    """Build a uniform JSON success response."""
    payload = {"success": True, "data": data}
    if message:
        payload["message"] = message
    if meta is not None:
        payload["meta"] = meta
    return jsonify(payload), status_code


def error_response(
    message: str,
    code: str = "BAD_REQUEST",
    status_code: int = 400,
    details: dict | list | None = None,
):
    """Build a uniform JSON error response without exposing internal details."""
    error_body = {
        "code": code,
        "message": message,
    }
    if details is not None:
        error_body["details"] = details

    return jsonify({"success": False, "error": error_body}), status_code
