"""Model package exports.

Importing models here makes them discoverable by Flask-Migrate / Alembic
when generating database migrations.
"""

from app.models.task import VALID_PRIORITIES, VALID_STATUSES, Task

__all__ = ["Task", "VALID_PRIORITIES", "VALID_STATUSES"]
