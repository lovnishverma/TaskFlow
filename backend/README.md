# TaskFlow Backend (Flask REST API)

The TaskFlow backend is a modular **Python Flask REST API** built using the application factory pattern, SQLAlchemy ORM, Alembic database migrations (`Flask-Migrate`), and Marshmallow request validation.

## Quick Start (Local Development)

1. **Create and activate a virtual environment** (from inside `backend/`):

   ```bash
   # Windows (PowerShell)
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Create your `.env` file**:

   ```bash
   copy .env.example .env   # Windows
   cp .env.example .env     # macOS / Linux
   ```

4. **Apply database migrations and seed sample tasks**:

   ```bash
   flask db upgrade
   flask seed-db --if-empty
   ```

5. **Run the development server**:

   ```bash
   flask run --debug
   ```

   The API will be available at `http://localhost:5000/api/v1`.

## Directory Overview

- `app/__init__.py` – Application factory (`create_app`) wiring config, extensions, blueprints, and error handlers.
- `app/config.py` – Environment-based settings (`DevelopmentConfig`, `TestingConfig`, `ProductionConfig`).
- `app/extensions.py` – Unbound SQLAlchemy, Flask-Migrate, and Flask-CORS extension instances.
- `app/models/` – SQLAlchemy database models (`Task`).
- `app/schemas/` – Marshmallow schemas for request validation and normalization.
- `app/services/` – Business logic and database query functions.
- `app/routes/` – HTTP blueprints (`/api/v1/health`, `/api/v1/tasks`).
- `app/errors/` – Custom exception classes and centralized JSON error handlers.
- `app/utils/` – Standardized JSON response helpers and sample data seeder.
- `migrations/` – Database schema migration scripts managed by Alembic.
- `tests/` – Automated `pytest` test suite.

## Useful Commands

```bash
# Run all tests
pytest -v

# Check linting and formatting
ruff check .
ruff format --check .

# Generate a new migration after editing a model
flask db migrate -m "Describe your schema change"
flask db upgrade
```
