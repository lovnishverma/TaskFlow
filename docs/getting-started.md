# Getting Started & Learning Roadmap

Welcome to **TaskFlow**! This guide walks you through running the project on your own computer—even if this is your very first full-stack app—and then takes you through an **8-stage learning roadmap**.

---

## Part 1: Running TaskFlow Locally

### 1. Check Prerequisites

Open a terminal and verify these tools are installed:

```bash
python --version   # Python 3.10+ (3.11+ recommended)
node --version     # Node.js 20+ or 22+
npm --version      # npm 10+
git --version      # Git
```

### 2. Set Up the Flask Backend

Open **Terminal 1** and navigate to the `backend` folder:

```bash
cd backend
```

Create and activate a Python virtual environment so TaskFlow's packages stay isolated:

```bash
# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

Install the backend dependencies:

```bash
pip install -r requirements.txt
```

Create your local `.env` configuration file from the template:

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Initialize the SQLite database using Flask-Migrate and seed 10 sample tasks:

```bash
flask db upgrade
flask seed-db --if-empty
```

Expected output:

```text
INFO  [alembic.runtime.migration] Running upgrade  -> 50ec0454359c, Initial tasks table
Seeded 10 sample tasks successfully.
```

Start the Flask API server:

```bash
flask run --debug
```

Verify it works by opening [http://localhost:5000/api/v1/health](http://localhost:5000/api/v1/health) in your browser. You should see:

```json
{
  "success": true,
  "data": {
    "status": "healthy",
    "database": "connected"
  },
  "message": "TaskFlow API is running."
}
```

### 3. Set Up the Vue.js Frontend

Keep Terminal 1 running, open **Terminal 2**, and navigate to `frontend`:

```bash
cd frontend
npm install
```

Create your frontend `.env` file:

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Start the Vite development server:

```bash
npm run dev
```

Open [http://localhost:5173](http://localhost:5173) in your browser. You should see the TaskFlow Dashboard populated with your 10 seeded tasks!

---

## Part 2: 8-Stage Beginner Learning Roadmap

Work through these stages in order while reading the actual files in this repository.

### Stage 1 – Project Setup
**What to learn:** Git, Python virtual environments, Node.js, npm, Flask, Vue.js, and Vite.
- Read `.gitignore`, `backend/requirements.txt`, and `frontend/package.json`.
- Understand why `.venv/` and `node_modules/` are never committed to Git.
- **Hands-on Exercise:** Create a new Git branch (`git checkout -b explore/stage-1`), inspect `backend/.env.example` vs `frontend/.env.example`, and start both servers simultaneously.
- **You should be able to explain:**
  - Why Python uses virtual environments and Node uses `node_modules`.
  - Why environment variables live in `.env` instead of source code.
  - What Vite does during `npm run dev` compared to `npm run build`.

### Stage 2 – Flask Fundamentals
**What to learn:** Application factory, routes, JSON responses, HTTP methods, request handling, and configuration.
- Read `backend/app/__init__.py`, `backend/app/config.py`, `backend/app/routes/tasks.py`, and `backend/app/errors/handlers.py`.
- **Hands-on Exercise:** Send a `POST /api/v1/tasks` request using `curl` (see `docs/api-reference.md`) with a blank title `""` and inspect the HTTP `400` JSON validation response.
- **You should be able to explain:**
  - Why `create_app()` is better than a global `app = Flask(__name__)`.
  - The difference between `PUT` (full replacement) and `PATCH` (partial update).
  - Why centralized error handlers prevent leaking Python stack traces.

### Stage 3 – Database Fundamentals
**What to learn:** SQLAlchemy models, CRUD operations, constraints, indexes, and Alembic migrations.
- Read `backend/app/models/task.py`, `backend/app/services/task_service.py`, and `backend/migrations/versions/`.
- **Hands-on Exercise:** Run `flask shell`, query all high-priority tasks using `Task.query.filter_by(priority="high").all()`, and inspect their timestamps.
- **You should be able to explain:**
  - How an ORM maps a Python class (`Task`) to a SQL table (`tasks`).
  - Why database migrations (`flask db migrate` / `flask db upgrade`) are safer than `db.create_all()` in real projects.
  - Why database indexes speed up filtering by `status` or `due_date`.

### Stage 4 – Vue.js Fundamentals
**What to learn:** Single-File Components (`.vue`), `<script setup>`, directives (`v-if`, `v-for`, `v-model`), reactivity (`ref`, `reactive`, `computed`, `watch`), lifecycle hooks (`onMounted`), props, and emits.
- Read `frontend/src/components/tasks/TaskCard.vue`, `TaskForm.vue`, `SearchBar.vue`, and `frontend/src/composables/useTaskForm.js`.
- **Hands-on Exercise:** Open `TaskCard.vue` and trace what happens when a user clicks the circle icon: `TaskCard` emits `toggle-status` → `TaskListView` catches `@toggle-status` → store updates backend.
- **You should be able to explain:**
  - When to use `ref()` vs `reactive()` vs `computed()`.
  - Why child components receive data via `props` and notify parents via `emits`.
  - How `v-model` works as two-way binding on form inputs and custom components.

### Stage 5 – Frontend and Backend Integration
**What to learn:** Axios service layer, REST APIs, `async/await`, CORS, loading spinners, and error alerts.
- Read `frontend/src/services/api.js`, `frontend/src/services/taskService.js`, and `backend/app/__init__.py` (CORS config).
- **Hands-on Exercise:** Open Chrome/Firefox DevTools → Network tab, click **New Task**, submit the form, and inspect both the `OPTIONS` preflight request and the `POST /api/v1/tasks` JSON response.
- **You should be able to explain:**
  - What CORS is and why browsers block requests from `localhost:5173` to `localhost:5000` unless Flask allows it.
  - Why centralizing Axios in `src/services/` is cleaner than calling `fetch()` inside every component.
  - How loading, empty, and error states improve user experience.

### Stage 6 – State Management
**What to learn:** Pinia stores (`state`, `getters`, `actions`) and when shared state is needed.
- Read `frontend/src/stores/taskStore.js` and `frontend/src/stores/notificationStore.js`.
- **Hands-on Exercise:** Toggle a task from `pending` to `completed` on `DashboardView` and notice how both the completion progress bar and stat cards update immediately without refreshing the browser.
- **You should be able to explain:**
  - When local `ref()` inside a component is enough vs when Pinia is the right choice.
  - How `useTaskStore` keeps `tasks`, `stats`, and `pagination` synchronized.

### Stage 7 – Testing and Code Quality
**What to learn:** Backend `pytest` tests, frontend `Vitest` tests, Ruff linting, ESLint, and Prettier.
- Read `backend/tests/test_tasks_api.py` and `frontend/tests/TaskForm.spec.js`.
- **Hands-on Exercise:** Write one new backend test verifying that `title` longer than 150 characters returns HTTP `400`, and run `pytest -v`.
- **You should be able to explain:**
  - Why backend tests use an in-memory SQLite database (`sqlite:///:memory:`).
  - Why frontend unit tests mock `apiClient` instead of requiring a live Flask server.
  - The difference between a linter (Ruff/ESLint) and a formatter (Ruff format/Prettier).

### Stage 8 – Deployment
**What to learn:** Production configuration, Gunicorn, Nginx, Docker, Docker Compose, and CI/CD.
- Read `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf`, `docker-compose.yml`, and `.github/workflows/ci.yml`.
- **Hands-on Exercise:** Run `docker compose up --build` (if Docker is installed), open `http://localhost:8080`, and inspect how Nginx serves the Vue build while proxying `/api/` to Flask.
- **You should be able to explain:**
  - Why Flask's built-in development server should never be used in production (use Gunicorn instead).
  - Why `frontend/nginx.conf` needs `try_files $uri $uri/ /index.html;` for Vue Router.
  - What GitHub Actions runs automatically on every push and pull request.
