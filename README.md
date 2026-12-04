# TaskFlow – Learn Full-Stack Development with Vue.js 3 and Flask

**TaskFlow** is a beginner-friendly, production-style Task Management web application built to teach modern full-stack development using **Vue.js 3** on the frontend and **Python Flask** on the backend.

Rather than squeezing everything into a toy single-file demo, TaskFlow models real industry architecture—clean API versioning, Marshmallow validation, SQLAlchemy + Alembic migrations, Pinia state management, Axios service layers, automated tests, Docker Compose, and GitHub Actions CI—while explaining every file in clear, accessible language.

---

## Live Deployment (Render)

- **Frontend (Vue.js Static Site):** https://taskflow-web-42ue.onrender.com/
- **Backend (Flask REST API):** https://taskflow-api-jb4z.onrender.com
- **API Health Check:** https://taskflow-api-jb4z.onrender.com/api/v1/health

> **Note:** Render free-tier web services sleep after 15 minutes of inactivity, so the first API request may take ~30–50 seconds while the backend wakes up.

---

## Features

- **Dashboard Overview:** Live task totals, pending/completed/overdue counts, completion progress bar, priority breakdown, and quick status toggles.
- **Full CRUD Task Management:** Create, view details, edit, toggle completion (`PATCH`), and delete tasks with confirmation modals.
- **Search, Filter, Sort & Pagination:** Case-insensitive title search (debounced), status/priority filters, sorting by created date/due date/priority/title, and paginated responses.
- **Validation & Friendly Feedback:** Client-side validation (`useTaskForm`) + server-side Marshmallow validation (`400 Bad Request` field errors), loading spinners, empty states, and toast notifications.
- **Sample Seed Data:** One command (`flask seed-db`) populates 10 educational tasks so you can explore the app immediately.

---

## Technology Stack

| Layer | Technologies |
| --- | --- |
| **Frontend** | Vue.js 3 (`<script setup>` Composition API), Vite 6, JavaScript (ES6+), Vue Router 4, Pinia 2, Axios, Bootstrap 5.3, Bootstrap Icons |
| **Backend** | Python 3.10+ / 3.11+, Flask 3.1, Flask-SQLAlchemy, Flask-Migrate (Alembic), Flask-CORS, Marshmallow 3, python-dotenv, Gunicorn |
| **Database** | SQLite (local development) & PostgreSQL 16 (Docker / production) |
| **Testing & Quality** | pytest, Ruff (Python lint & format), Vitest, Vue Test Utils, ESLint, Prettier |
| **DevOps** | Docker, Docker Compose, Nginx, GitHub Actions CI |

---

## Screenshots & UI Views

Run the app locally or via Docker to explore all 6 views:

1. **Dashboard (`/`)** – Summary KPI cards, completion progress bar, priority breakdown, and recent tasks.
2. **Task Directory (`/tasks`)** – Debounced search bar, status/priority/sort controls, responsive `TaskCard` grid, and pagination.
3. **Create Task (`/tasks/new`)** – Validated form with live character counters and date picker.
4. **Task Details (`/tasks/:id`)** – Full task metadata, overdue badge, quick status toggle, edit, and delete confirmation modal.
5. **Edit Task (`/tasks/:id/edit`)** – Pre-populated form synchronized via `watch()`.
6. **404 Not Found** – Clean fallback page for unknown URLs.

---

## System Architecture

```mermaid
flowchart LR
    Browser["Browser (Vue.js 3 SPA)"] -->|"Axios HTTP / JSON"| API["Flask REST API (/api/v1)"]
    API -->|"Marshmallow Validation"| Service["Service Layer (task_service.py)"]
    Service -->|"SQLAlchemy ORM"| DB[("SQLite / PostgreSQL")]
```

Read the full architectural walkthrough (with sequence diagrams) in [docs/architecture.md](docs/architecture.md).

---

## Project Structure

```text
TaskFlow/
├── backend/
│   ├── app/
│   │   ├── __init__.py          # Flask application factory (create_app)
│   │   ├── config.py            # Development / Testing / Production configs
│   │   ├── extensions.py        # SQLAlchemy, Migrate, and CORS instances
│   │   ├── cli.py               # Custom commands (flask seed-db, init-db)
│   │   ├── models/              # SQLAlchemy Task model & constraints
│   │   ├── routes/              # Versioned Blueprints (/api/v1/tasks, /health)
│   │   ├── services/            # Business logic & database queries
│   │   ├── schemas/             # Marshmallow validation & normalization
│   │   ├── utils/               # JSON response helpers & sample data seeder
│   │   └── errors/              # Custom exceptions & JSON error handlers
│   ├── migrations/              # Alembic database migration scripts
│   ├── tests/                   # pytest API & service tests
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── pyproject.toml           # Ruff & pytest configuration
│   ├── requirements.txt         # Pinned Python dependencies
│   ├── run.py
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── assets/styles/       # Design tokens & custom CSS
│   │   ├── components/          # Reusable UI (common/, layout/, tasks/)
│   │   ├── composables/         # useTaskForm, useDebounce
│   │   ├── router/              # Vue Router routes
│   │   ├── services/            # Axios client & taskService API calls
│   │   ├── stores/              # Pinia stores (taskStore, notificationStore)
│   │   ├── utils/               # Date & badge formatters
│   │   ├── views/               # 6 page views
│   │   ├── App.vue
│   │   └── main.js
│   ├── tests/                   # Vitest + Vue Test Utils specs
│   ├── Dockerfile
│   ├── nginx.conf               # SPA history fallback & /api proxy
│   ├── eslint.config.js
│   ├── package.json
│   ├── vite.config.js
│   └── .env.example
│
├── docs/                        # Step-by-step beginner guides
├── .github/workflows/ci.yml     # Automated lint, test & build pipeline
├── docker-compose.yml           # PostgreSQL + Flask + Nginx stack
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

---

## Prerequisites

- **Python 3.10+** (3.11+ recommended)
- **Node.js 20+** (22+ recommended) and **npm**
- **Git**
- *(Optional)* **Docker & Docker Compose** for containerized setup

---

## Quick Start (Local Development)

### 1. Start the Flask Backend (Terminal 1)

```bash
cd backend

# Create and activate virtual environment
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS / Linux:      source .venv/bin/activate

pip install -r requirements.txt

# Configure environment variables
# Windows: copy .env.example .env
# macOS / Linux: cp .env.example .env

# Create SQLite database tables & seed sample tasks
flask db upgrade
flask seed-db --if-empty

# Start API server at http://localhost:5000
flask run --debug
```

### 2. Start the Vue.js Frontend (Terminal 2)

```bash
cd frontend
npm install

# Configure API URL
# Windows: copy .env.example .env
# macOS / Linux: cp .env.example .env

# Start Vite dev server at http://localhost:5173
npm run dev
```

Open **[http://localhost:5173](http://localhost:5173)** in your browser!

---

## API Overview

All endpoints live under `/api/v1`:

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/api/v1/health` | Health check + DB connectivity |
| `GET` | `/api/v1/tasks` | List tasks (filter, search, sort, paginate) |
| `GET` | `/api/v1/tasks/stats` | Dashboard statistics |
| `GET` | `/api/v1/tasks/<id>` | Fetch a single task |
| `POST` | `/api/v1/tasks` | Create a task (`201 Created`) |
| `PUT` | `/api/v1/tasks/<id>` | Full update (`200 OK`) |
| `PATCH` | `/api/v1/tasks/<id>` | Partial update (`200 OK`) |
| `DELETE` | `/api/v1/tasks/<id>` | Delete a task (`204 No Content`) |

See full request/response examples in [docs/api-reference.md](docs/api-reference.md).

---

## Running Tests & Quality Checks

### Backend (`backend/`)

```bash
pytest -v
ruff check .
ruff format --check .
```

### Frontend (`frontend/`)

```bash
npm run test
npm run lint
npm run format:check
npm run build
```

---

## Docker Setup (Optional)

Run PostgreSQL, Flask + Gunicorn, and Nginx + Vue together:

```bash
docker compose up --build
```

Then open **[http://localhost:8080](http://localhost:8080)**. See [docs/deployment-guide.md](docs/deployment-guide.md) for logs, database resets, and cloud deployment instructions.

---

## Beginner Learning Roadmap

Follow the structured 8-stage curriculum inside [docs/getting-started.md](docs/getting-started.md):

1. **Stage 1 – Project Setup:** Git, venv, npm, Flask, Vue.js, Vite
2. **Stage 2 – Flask Fundamentals:** Application factory, routes, JSON, config
3. **Stage 3 – Database Fundamentals:** SQLAlchemy models, CRUD, migrations
4. **Stage 4 – Vue.js Fundamentals:** `<script setup>`, `ref`, `reactive`, `computed`, `watch`, props/emits
5. **Stage 5 – Frontend & Backend Integration:** Axios, REST, CORS, loading & error states
6. **Stage 6 – State Management:** Pinia stores and shared reactive state
7. **Stage 7 – Testing & Code Quality:** `pytest`, `Vitest`, Ruff, ESLint, Prettier
8. **Stage 8 – Deployment:** Gunicorn, Nginx, Docker Compose, cloud hosting

---

## Documentation Index

- [Getting Started & Learning Roadmap](docs/getting-started.md)
- [System Architecture](docs/architecture.md)
- [Backend Guide](docs/backend-guide.md)
- [Frontend Guide](docs/frontend-guide.md)
- [REST API Reference](docs/api-reference.md)
- [Database Design](docs/database-design.md)
- [Testing Guide](docs/testing-guide.md)
- [Docker & Deployment Guide](docs/deployment-guide.md)
- [Deploying on Render](docs/render-deployment.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Glossary](docs/glossary.md)

---

## Contributing & License

- Read [CONTRIBUTING.md](CONTRIBUTING.md) for workflow and commit conventions.
- Licensed under the [MIT License](LICENSE).
