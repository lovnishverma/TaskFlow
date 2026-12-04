"""Pytest fixtures shared across backend tests.

Why this file exists:
    Pytest automatically discovers `conftest.py`. Putting `app`, `client`, and
    sample task fixtures here keeps every test file concise and isolated:
    each test gets a fresh in-memory SQLite database.
"""

from datetime import date, timedelta

import pytest

from app import create_app
from app.extensions import db
from app.models.task import Task


@pytest.fixture()
def app():
    """Create a Flask app configured for testing with an in-memory database."""
    flask_app = create_app("testing")

    with flask_app.app_context():
        db.create_all()
        yield flask_app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    """Return a Flask test client for sending simulated HTTP requests."""
    return app.test_client()


@pytest.fixture()
def sample_tasks(app):
    """Insert a small predictable set of tasks for list/filter/stats tests."""
    today = date.today()
    tasks = [
        Task(
            title="Write API documentation",
            description="Document every endpoint with examples.",
            status="pending",
            priority="high",
            due_date=today - timedelta(days=1),  # overdue
        ),
        Task(
            title="Build Vue TaskCard component",
            description="Display title, priority badge, and action buttons.",
            status="pending",
            priority="medium",
            due_date=today,
        ),
        Task(
            title="Configure Flask application factory",
            description="Set up config classes and blueprints.",
            status="completed",
            priority="low",
            due_date=today + timedelta(days=3),
        ),
    ]
    db.session.add_all(tasks)
    db.session.commit()
    return tasks
