"""Marshmallow schemas for request validation and serialization.

Why this file exists:
    Never trust raw JSON coming from the internet. Marshmallow schemas act
    as a security and quality gatekeeper at the edge of our API:
    - They check field types, string lengths, and allowed values.
    - They strip accidental leading/trailing whitespace.
    - They return clear field-by-field error messages when input is invalid.
"""

from marshmallow import Schema, ValidationError, fields, pre_load, validate, validates

from app.models.task import VALID_PRIORITIES, VALID_STATUSES


class _BaseTaskInputSchema(Schema):
    """Shared input normalization and validation rules for task payloads."""

    @pre_load
    def normalize_inputs(self, data: dict, **kwargs) -> dict:
        """Trim strings and convert empty due_date strings to None."""
        if not isinstance(data, dict):
            return data

        cleaned = dict(data)
        if isinstance(cleaned.get("title"), str):
            cleaned["title"] = cleaned["title"].strip()
        if isinstance(cleaned.get("description"), str):
            cleaned["description"] = cleaned["description"].strip()
        if cleaned.get("due_date") == "":
            cleaned["due_date"] = None
        if isinstance(cleaned.get("status"), str):
            cleaned["status"] = cleaned["status"].strip().lower()
        if isinstance(cleaned.get("priority"), str):
            cleaned["priority"] = cleaned["priority"].strip().lower()
        return cleaned


class TaskCreateSchema(_BaseTaskInputSchema):
    """Validates POST /api/v1/tasks request payloads."""

    title = fields.String(
        required=True,
        validate=validate.Length(
            min=1, max=150, error="Title must be between 1 and 150 characters."
        ),
    )
    description = fields.String(
        load_default="",
        allow_none=True,
        validate=validate.Length(max=2000, error="Description cannot exceed 2000 characters."),
    )
    status = fields.String(
        load_default="pending",
        validate=validate.OneOf(
            VALID_STATUSES,
            error=f"Status must be one of: {', '.join(VALID_STATUSES)}.",
        ),
    )
    priority = fields.String(
        load_default="medium",
        validate=validate.OneOf(
            VALID_PRIORITIES,
            error=f"Priority must be one of: {', '.join(VALID_PRIORITIES)}.",
        ),
    )
    due_date = fields.Date(load_default=None, allow_none=True)

    @validates("description")
    def validate_description(self, value: str | None) -> None:
        if value is not None and len(value) > 2000:
            raise ValidationError("Description cannot exceed 2000 characters.")


class TaskUpdateSchema(_BaseTaskInputSchema):
    """Validates full replacement PUT /api/v1/tasks/<id> payloads."""

    title = fields.String(
        required=True,
        validate=validate.Length(
            min=1, max=150, error="Title must be between 1 and 150 characters."
        ),
    )
    description = fields.String(
        load_default="",
        allow_none=True,
        validate=validate.Length(max=2000, error="Description cannot exceed 2000 characters."),
    )
    status = fields.String(
        required=True,
        validate=validate.OneOf(
            VALID_STATUSES,
            error=f"Status must be one of: {', '.join(VALID_STATUSES)}.",
        ),
    )
    priority = fields.String(
        required=True,
        validate=validate.OneOf(
            VALID_PRIORITIES,
            error=f"Priority must be one of: {', '.join(VALID_PRIORITIES)}.",
        ),
    )
    due_date = fields.Date(load_default=None, allow_none=True)


class TaskPatchSchema(_BaseTaskInputSchema):
    """Validates partial update PATCH /api/v1/tasks/<id> payloads."""

    title = fields.String(
        validate=validate.Length(
            min=1, max=150, error="Title must be between 1 and 150 characters."
        ),
    )
    description = fields.String(
        allow_none=True,
        validate=validate.Length(max=2000, error="Description cannot exceed 2000 characters."),
    )
    status = fields.String(
        validate=validate.OneOf(
            VALID_STATUSES,
            error=f"Status must be one of: {', '.join(VALID_STATUSES)}.",
        ),
    )
    priority = fields.String(
        validate=validate.OneOf(
            VALID_PRIORITIES,
            error=f"Priority must be one of: {', '.join(VALID_PRIORITIES)}.",
        ),
    )
    due_date = fields.Date(allow_none=True)


class TaskQuerySchema(Schema):
    """Validates query string parameters for GET /api/v1/tasks."""

    status = fields.String(
        load_default=None,
        validate=validate.OneOf(
            VALID_STATUSES,
            error=f"Status filter must be one of: {', '.join(VALID_STATUSES)}.",
        ),
    )
    priority = fields.String(
        load_default=None,
        validate=validate.OneOf(
            VALID_PRIORITIES,
            error=f"Priority filter must be one of: {', '.join(VALID_PRIORITIES)}.",
        ),
    )
    search = fields.String(load_default=None, validate=validate.Length(max=150))
    sort_by = fields.String(
        load_default="created_at",
        validate=validate.OneOf(["created_at", "updated_at", "due_date", "priority", "title"]),
    )
    order = fields.String(
        load_default="desc",
        validate=validate.OneOf(["asc", "desc"]),
    )
    page = fields.Integer(load_default=1, validate=validate.Range(min=1))
    per_page = fields.Integer(load_default=10, validate=validate.Range(min=1, max=100))

    @pre_load
    def clean_empty_params(self, data: dict, **kwargs) -> dict:
        """Ignore empty string query params (e.g., ?status=&priority=)."""
        cleaned = {}
        for key, value in data.items():
            if isinstance(value, str):
                stripped = value.strip()
                if stripped == "":
                    continue
                cleaned[key] = (
                    stripped.lower()
                    if key in {"status", "priority", "sort_by", "order"}
                    else stripped
                )
            else:
                cleaned[key] = value
        return cleaned
