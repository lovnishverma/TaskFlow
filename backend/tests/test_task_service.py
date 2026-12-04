"""Unit tests for the backend task_service module."""

import pytest

from app.errors.exceptions import ResourceNotFoundError
from app.services import task_service


def test_service_create_and_fetch_task(app):
    """task_service.create_task persists data that get_task_by_id retrieves."""
    created = task_service.create_task(
        {
            "title": "Service layer test",
            "description": "Verify direct service calls",
            "priority": "medium",
            "status": "pending",
        }
    )

    fetched = task_service.get_task_by_id(created.id)
    assert fetched.id == created.id
    assert fetched.title == "Service layer test"


def test_service_missing_task_raises_not_found(app):
    """task_service.get_task_by_id raises ResourceNotFoundError for unknown IDs."""
    with pytest.raises(ResourceNotFoundError):
        task_service.get_task_by_id(424242)


def test_service_empty_stats(app):
    """get_task_stats returns zeros when no tasks exist."""
    stats = task_service.get_task_stats()
    assert stats["total"] == 0
    assert stats["completion_rate"] == 0.0
    assert stats["by_priority"] == {"high": 0, "medium": 0, "low": 0}
