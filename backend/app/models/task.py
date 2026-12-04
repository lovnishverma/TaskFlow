"""SQLAlchemy Task model definition.

Why this file exists:
    Models define the shape of our database tables using Python classes.
    SQLAlchemy maps each instance of `Task` to a row in the `tasks` table,
    allowing us to query and persist records without writing raw SQL strings.
"""

from datetime import datetime, timezone

from app.extensions import db

VALID_STATUSES = ("pending", "completed")
VALID_PRIORITIES = ("low", "medium", "high")


def utc_now() -> datetime:
    """Return the current timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)


class Task(db.Model):
    """Represents a single to-do task in TaskFlow."""

    __tablename__ = "tasks"

    # Database-level CHECK constraints enforce valid enum values even if
    # another script writes directly to the database outside Flask.
    __table_args__ = (
        db.CheckConstraint(
            "status IN ('pending', 'completed')",
            name="ck_tasks_valid_status",
        ),
        db.CheckConstraint(
            "priority IN ('low', 'medium', 'high')",
            name="ck_tasks_valid_priority",
        ),
        # Composite index speeds up the most common filter combination.
        db.Index("ix_tasks_status_priority", "status", "priority"),
    )

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False, index=True)
    description = db.Column(db.Text, nullable=False, default="")
    status = db.Column(db.String(20), nullable=False, default="pending", index=True)
    priority = db.Column(db.String(20), nullable=False, default="medium", index=True)
    due_date = db.Column(db.Date, nullable=True, index=True)
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=utc_now)
    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=utc_now,
        onupdate=utc_now,
    )

    def to_dict(self) -> dict:
        """Convert the Task model instance into a JSON-serializable dictionary."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description or "",
            "status": self.status,
            "priority": self.priority,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def __repr__(self) -> str:
        return f"<Task id={self.id} title={self.title!r} status={self.status!r}>"
