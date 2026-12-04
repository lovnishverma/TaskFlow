# Contributing to TaskFlow

Thank you for contributing to **TaskFlow**! Because this repository is designed to help beginners learn full-stack development with Vue.js 3 and Flask, clarity and readability are our top priorities.

## Development Workflow

1. **Fork and clone** the repository:

   ```bash
   git clone https://github.com/your-username/taskflow.git
   cd taskflow
   ```

2. **Create a feature branch** from `main`:

   ```bash
   git checkout -b feat/add-task-categories
   ```

3. **Keep changes focused**:
   - Follow the existing folder structure (`routes/` for HTTP, `services/` for business logic, `schemas/` for validation, `components/` for reusable UI).
   - Add helpful comments explaining *why* non-obvious logic exists.
   - Add or update unit/integration tests for any new feature or bug fix.

## Commit Message Style

Use clear, descriptive commit messages following the **Conventional Commits** convention:

- `feat: add task priority filter to TaskListView`
- `fix: handle empty due_date string in TaskCreateSchema`
- `docs: add troubleshooting step for Windows venv activation`
- `test: add Vitest spec for TaskForm validation`
- `refactor: extract date formatting helpers into formatters.js`

## Pre-Pull Request Checklist

Run all checks locally before opening a Pull Request:

### Backend (`backend/`)

```bash
ruff check .
ruff format --check .
pytest -v
```

### Frontend (`frontend/`)

```bash
npm run lint
npm run format:check
npm run test
npm run build
```

If all checks pass, push your branch and open a Pull Request describing what you changed and how to test it!
