# Database Design

TaskFlow uses **SQLAlchemy ORM** so the exact same Python model works against **SQLite** in local development and **PostgreSQL** in Docker/production.

## Schema Diagram

```mermaid
erDiagram
    TASKS {
        INTEGER id PK "Auto-incrementing primary key"
        VARCHAR_150 title "Required, indexed for search"
        TEXT description "Optional task notes"
        VARCHAR_20 status "pending | completed (indexed, CHECK)"
        VARCHAR_20 priority "low | medium | high (indexed, CHECK)"
        DATE due_date "Optional due date (indexed)"
        DATETIME created_at "UTC creation timestamp"
        DATETIME updated_at "UTC last-modified timestamp"
    }
```

## Constraints & Indexes (`backend/app/models/task.py`)

- **Primary Key (`id`):** Uniquely identifies every task row.
- **Check Constraints:**
  - `ck_tasks_valid_status`: Ensures `status` can only be `'pending'` or `'completed'`.
  - `ck_tasks_valid_priority`: Ensures `priority` can only be `'low'`, `'medium'`, or `'high'`.
- **Indexes:**
  - Single-column indexes on `title`, `status`, `priority`, and `due_date` accelerate searching, overdue queries, and sorting.
  - Composite index `ix_tasks_status_priority` speeds up filtering by both `status` and `priority` simultaneously.

## Database Migrations with Flask-Migrate (Alembic)

Never drop and recreate tables once you have real data. Instead, TaskFlow tracks schema changes in versioned Python migration files under `backend/migrations/versions/`:

1. Edit `backend/app/models/task.py` (for example, add a new column).
2. Generate a migration script:
   ```bash
   flask db migrate -m "Add category column to tasks"
   ```
3. Review the generated file inside `backend/migrations/versions/`.
4. Apply the change to your database:
   ```bash
   flask db upgrade
   ```
5. To undo the last migration if needed:
   ```bash
   flask db downgrade
   ```
