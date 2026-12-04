"""RESTful API routes for Task management (/api/v1/tasks).

Why this file exists:
    Blueprints organize related HTTP endpoints into modular groups.
    Each route follows a clean 3-step rhythm:
      1. Validate incoming query params or JSON body with a Marshmallow schema.
      2. Delegate business logic and database work to `task_service`.
      3. Return a standardized JSON response with the proper HTTP status code.
"""

from flask import Blueprint, request

from app.errors.exceptions import ValidationFailedError
from app.schemas.task_schema import (
    TaskCreateSchema,
    TaskPatchSchema,
    TaskQuerySchema,
    TaskUpdateSchema,
)
from app.services import task_service
from app.utils.responses import success_response

tasks_bp = Blueprint("tasks", __name__, url_prefix="/tasks")

_create_schema = TaskCreateSchema()
_update_schema = TaskUpdateSchema()
_patch_schema = TaskPatchSchema()
_query_schema = TaskQuerySchema()


def _require_json_dict() -> dict:
    """Parse the request body as a JSON object or raise a clear 400 error."""
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        raise ValidationFailedError("Request body must be a valid JSON object.")
    return payload


@tasks_bp.get("")
def get_tasks():
    """List tasks with optional filtering, title search, sorting, and pagination."""
    filters = _query_schema.load(request.args.to_dict())
    tasks, pagination_meta = task_service.list_tasks(filters)

    return success_response(
        data=[task.to_dict() for task in tasks],
        meta={"pagination": pagination_meta},
        status_code=200,
    )


@tasks_bp.get("/stats")
def get_stats():
    """Return dashboard task statistics (counts by status, priority, overdue)."""
    stats = task_service.get_task_stats()
    return success_response(data=stats, status_code=200)


@tasks_bp.get("/<int:task_id>")
def get_task(task_id: int):
    """Retrieve a single task by ID."""
    task = task_service.get_task_by_id(task_id)
    return success_response(data=task.to_dict(), status_code=200)


@tasks_bp.post("")
def create_task():
    """Create a new task and return HTTP 201 Created."""
    raw_payload = _require_json_dict()
    validated_data = _create_schema.load(raw_payload)
    task = task_service.create_task(validated_data)

    return success_response(
        data=task.to_dict(),
        message="Task created successfully.",
        status_code=201,
    )


@tasks_bp.put("/<int:task_id>")
def replace_task(task_id: int):
    """Replace all editable fields of an existing task (HTTP 200 OK)."""
    raw_payload = _require_json_dict()
    validated_data = _update_schema.load(raw_payload)
    task = task_service.update_task(task_id, validated_data, partial=False)

    return success_response(
        data=task.to_dict(),
        message="Task updated successfully.",
        status_code=200,
    )


@tasks_bp.patch("/<int:task_id>")
def patch_task(task_id: int):
    """Partially update one or more fields of an existing task (HTTP 200 OK)."""
    raw_payload = _require_json_dict()
    if not raw_payload:
        raise ValidationFailedError("Provide at least one field to update.")

    validated_data = _patch_schema.load(raw_payload)
    task = task_service.update_task(task_id, validated_data, partial=True)

    return success_response(
        data=task.to_dict(),
        message="Task updated successfully.",
        status_code=200,
    )


@tasks_bp.delete("/<int:task_id>")
def delete_task(task_id: int):
    """Delete a task permanently and return HTTP 204 No Content."""
    task_service.delete_task(task_id)
    return "", 204
