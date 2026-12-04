"""Demo seed data generator for TaskFlow.

Why this file exists:
    An empty dashboard feels lifeless to a beginner launching the app for the
    first time. Running `flask seed-db` inserts realistic sample tasks so you
    can immediately explore filtering, searching, stats, and pagination.
"""

from datetime import date, timedelta

from app.extensions import db
from app.models.task import Task


def seed_sample_tasks(if_empty: bool = False) -> int:
    """Insert sample educational tasks into the database.

    Args:
        if_empty: When True, skips seeding if any tasks already exist.

    Returns:
        Number of tasks inserted.
    """
    if if_empty and Task.query.count() > 0:
        return 0

    today = date.today()
    sample_tasks = [
        {
            "title": "Explore Flask application factory pattern",
            "description": "Read backend/app/__init__.py to see how create_app() wires extensions, blueprints, and error handlers together.",
            "status": "completed",
            "priority": "high",
            "due_date": today - timedelta(days=2),
        },
        {
            "title": "Review SQLAlchemy Task model and constraints",
            "description": "Inspect backend/app/models/task.py and understand how Python classes map to database tables and indexes.",
            "status": "completed",
            "priority": "medium",
            "due_date": today - timedelta(days=1),
        },
        {
            "title": "Test REST API endpoints with curl or Postman",
            "description": "Send GET, POST, PATCH, and DELETE requests to /api/v1/tasks and inspect the JSON responses.",
            "status": "pending",
            "priority": "high",
            "due_date": today - timedelta(days=1),  # Intentionally overdue for dashboard demo
        },
        {
            "title": "Understand Vue 3 Composition API reactivity",
            "description": "Compare ref(), reactive(), computed(), and watch() in frontend/src/composables/useTaskForm.js.",
            "status": "pending",
            "priority": "high",
            "due_date": today,
        },
        {
            "title": "Trace Axios service layer and CORS headers",
            "description": "Open browser DevTools Network tab to watch Vue talk to Flask across ports 5173 and 5000.",
            "status": "pending",
            "priority": "medium",
            "due_date": today + timedelta(days=1),
        },
        {
            "title": "Learn Pinia centralized state management",
            "description": "Examine frontend/src/stores/taskStore.js to see how components share task lists and statistics.",
            "status": "pending",
            "priority": "medium",
            "due_date": today + timedelta(days=2),
        },
        {
            "title": "Run pytest and Vitest test suites",
            "description": "Execute automated backend and frontend tests to verify CRUD behavior and form validation.",
            "status": "pending",
            "priority": "high",
            "due_date": today + timedelta(days=3),
        },
        {
            "title": "Practice adding a new filter or field",
            "description": "Try adding an optional category tag or priority sort enhancement as a hands-on exercise.",
            "status": "pending",
            "priority": "low",
            "due_date": today + timedelta(days=5),
        },
        {
            "title": "Containerize full stack with Docker Compose",
            "description": "Run docker compose up --build to launch PostgreSQL, Flask, and Nginx together.",
            "status": "pending",
            "priority": "low",
            "due_date": today + timedelta(days=7),
        },
        {
            "title": "Read the beginner glossary and troubleshooting guide",
            "description": "Review docs/glossary.md and docs/troubleshooting.md to solidify full-stack vocabulary.",
            "status": "completed",
            "priority": "low",
            "due_date": None,
        },
    ]

    for item in sample_tasks:
        db.session.add(Task(**item))

    db.session.commit()
    return len(sample_tasks)
