# Backend Guide (Python Flask)

This guide explains how the Flask backend is structured and how each layer works together.

## 1. Application Factory (`app/__init__.py`)

Instead of creating `app = Flask(__name__)` at the top level of a file, TaskFlow defines `create_app(config_name)`:

- Loads the right configuration class (`DevelopmentConfig`, `TestingConfig`, or `ProductionConfig`).
- Configures Python `logging`.
- Initializes extensions (`db.init_app(app)`, `migrate.init_app(app, db)`, `cors.init_app(app, ...)`).
- Registers versioned API blueprints under `/api/v1`.
- Attaches centralized JSON error handlers and custom CLI commands (`flask seed-db`).

**Why it matters:** Tests can call `create_app("testing")` to spin up an isolated app with an in-memory database without ever affecting your local development database.

## 2. Configuration (`app/config.py`)

All sensitive or environment-specific settings come from environment variables loaded via `python-dotenv`:

- `SECRET_KEY`: Used by Flask for cryptographic signing.
- `DATABASE_URL`: Points to `sqlite:///taskflow_dev.db` locally or `postgresql://...` in Docker/production.
- `CORS_ORIGINS`: Controls which browser origins can call the API.
- `LOG_LEVEL`: Controls verbosity (`DEBUG`, `INFO`, `WARNING`, `ERROR`).

## 3. Request Validation (`app/schemas/task_schema.py`)

Marshmallow schemas validate incoming JSON before it ever reaches the database:

- `TaskCreateSchema` checks that `title` is 1–150 characters (after stripping whitespace), `status` is `pending` or `completed`, and `priority` is `low`, `medium`, or `high`.
- Empty `due_date: ""` strings from HTML `<input type="date">` elements are normalized to `None`.
- Invalid payloads automatically trigger a `ValidationError`, which our error handler converts into HTTP `400` JSON with field-level details.

## 4. Service Layer (`app/services/task_service.py`)

Routes (`app/routes/tasks.py`) stay thin—they only parse HTTP input and return HTTP responses. All database queries and business rules live in `task_service.py`:

- `list_tasks(filters)`: Applies `status`, `priority`, case-insensitive `search` (`Task.title.ilike(...)`), custom `priority` ranking, and SQLAlchemy `.paginate(...)`.
- `get_task_by_id(task_id)`: Fetches a task or raises `ResourceNotFoundError`.
- `create_task(data)`, `update_task(task_id, data, partial)`, `delete_task(task_id)`: Perform transactional writes with `db.session.commit()`.
- `get_task_stats()`: Computes total, pending, completed, overdue, due-today, completion rate, and counts grouped by priority.

## 5. Centralized Error Handling (`app/errors/handlers.py`)

A REST API consumed by Vue.js should **never** return HTML error pages or raw Python tracebacks. `register_error_handlers(app)` catches:

- `AppError` (custom domain errors like `ResourceNotFoundError` → 404)
- `ValidationError` (Marshmallow errors → 400)
- `HTTPException` (404 unknown route, 405 wrong HTTP method)
- `SQLAlchemyError` & generic `Exception` (logged internally via `logger.exception(...)`, returning a safe 500 JSON message to the client)

## 6. CORS Configuration

During local development, Vue runs on `http://localhost:5173` while Flask runs on `http://localhost:5000`. Browsers enforce the **Same-Origin Policy** and block cross-port requests unless the backend responds with `Access-Control-Allow-Origin`. `Flask-CORS` adds those headers only for routes matching `/api/*` and origins listed in `CORS_ORIGINS`.
