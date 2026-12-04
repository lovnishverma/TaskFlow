# Troubleshooting Guide

Running into an issue? Most beginner setup errors have quick fixes below.

---

## 1. Frontend says "Cannot reach the Flask backend server" or "API Offline"

**Causes & Fixes:**
1. Check that the Flask server is running in Terminal 1 (`flask run --debug` inside `backend/`).
2. Confirm Flask is listening on port `5000` by visiting `http://localhost:5000/api/v1/health`.
3. Verify `frontend/.env` exists and has `VITE_API_BASE_URL=http://localhost:5000/api/v1`.
4. After editing `.env` in Vite, **restart `npm run dev`** so Vite reloads the new environment variable.

---

## 2. Browser Console Shows a CORS Error

Example error: `Access to XMLHttpRequest at 'http://localhost:5000/api/v1/tasks' from origin 'http://localhost:5173' has been blocked by CORS policy.`

**Fix:**
1. Open `backend/.env` and check `CORS_ORIGINS`:
   ```env
   CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
   ```
2. If Vite started on a different port (like `5174`), add `http://localhost:5174` to `CORS_ORIGINS`.
3. Restart the Flask server.

---

## 3. PowerShell Blocks `.venv\Scripts\Activate.ps1` on Windows

Error: `cannot be loaded because running scripts is disabled on this system.`

**Fix:** Run this once in PowerShell for your user account, then re-activate:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\.venv\Scripts\Activate.ps1
```

Or invoke tools directly without activating: `.\.venv\Scripts\python.exe -m flask run --debug`.

---

## 4. `no such table: tasks` Error from SQLAlchemy

**Cause:** You started Flask before running database migrations.

**Fix:** Inside `backend/` (with virtual environment active):

```bash
flask db upgrade
flask seed-db --if-empty
```

---

## 5. Port 5000 Already in Use (Common on macOS)

macOS AirPlay Receiver listens on port `5000` by default.

**Fix:** Either disable AirPlay Receiver in macOS System Settings, or run Flask on port `5001`:

```bash
flask run --debug --port 5001
```

And update `frontend/.env` to:

```env
VITE_API_BASE_URL=http://localhost:5001/api/v1
```

---

## 6. Resetting Your Local Development Database

If you want a clean slate with fresh sample data:

1. Stop the Flask server (`Ctrl+C`).
2. Delete `backend/instance/taskflow_dev.db`.
3. Recreate tables and seed tasks:
   ```bash
   flask db upgrade
   flask seed-db
   ```

---

## 7. Docker Container Fails on Startup

**Fix:**
1. Make sure Docker Desktop is running.
2. Inspect logs:
   ```bash
   docker compose logs -f backend
   ```
3. Rebuild cleanly if dependencies changed:
   ```bash
   docker compose down
   docker compose up --build
   ```
