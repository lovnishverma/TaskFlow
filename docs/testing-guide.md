# Testing Guide

Automated tests give you confidence to refactor code without accidentally breaking existing features.

## Backend Testing (`pytest`)

Backend tests live in `backend/tests/` and run against a fresh **in-memory SQLite database** (`TestingConfig` in `app/config.py`), so they never modify your development database.

### Running Backend Tests

```bash
cd backend
# Make sure your virtual environment is active
pytest -v
```

### What Backend Tests Verify

- **`tests/test_tasks_api.py`**:
  - Empty list response and pagination metadata
  - `POST /api/v1/tasks` creation (`201`) and field trimming
  - Validation failures (`400`) for blank title, invalid status, invalid priority
  - `GET /api/v1/tasks/<id>` (`200` vs `404`)
  - Full replacement (`PUT`) and partial updates (`PATCH`)
  - Permanent deletion (`DELETE` → `204`, followed by `404`)
  - Filtering (`status`, `priority`), title searching, logical priority sorting, and pagination
  - `GET /api/v1/tasks/stats` calculations (including overdue & due-today counts)
- **`tests/test_task_service.py`**:
  - Direct unit tests for `task_service` and `ResourceNotFoundError`
- **`tests/test_health_and_errors.py`**:
  - `/api/v1/health` database ping
  - JSON `404` on unknown routes
  - Clean `400` on malformed JSON bodies
  - CORS `Access-Control-Allow-Origin` header verification

---

## Frontend Testing (`Vitest` + `Vue Test Utils`)

Frontend tests live in `frontend/tests/` and run in Node using `jsdom` (a simulated browser DOM).

### Running Frontend Tests

```bash
cd frontend
npm run test
```

Run in watch mode while developing:

```bash
npm run test:watch
```

### What Frontend Tests Verify

- **`tests/TaskCard.spec.js`**: Renders task details, priority/status badges, and emits `toggle-status` and `delete` events.
- **`tests/TaskForm.spec.js`**: Blocks blank titles with a friendly error message, emits trimmed payloads on valid submit, and populates inputs from `initialTask`.
- **`tests/SearchBar.spec.js`**: Uses Vitest fake timers to verify 300ms input debouncing before emitting `update:modelValue`.
- **`tests/taskService.spec.js`**: Mocks Axios to verify empty query params are stripped and response payloads are unwrapped cleanly.
- **`tests/taskStore.spec.js`**: Tests Pinia store actions (`fetchTasks`, `toggleTaskStatus`, `updateFilters`).

---

## Code Quality Checks (Linters & Formatters)

### Backend (Ruff)

```bash
cd backend
ruff check .
ruff format --check .
```

### Frontend (ESLint & Prettier)

```bash
cd frontend
npm run lint
npm run format:check
```
