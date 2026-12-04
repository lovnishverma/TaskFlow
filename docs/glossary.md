# Full-Stack Development Glossary

Plain-English definitions of key terms used across TaskFlow.

- **API (Application Programming Interface):** A structured set of URLs and rules that lets one program (our Vue frontend) ask another program (our Flask backend) to read or update data.
- **Application Factory:** A Python function (`create_app()`) that builds and configures a Flask app on demand instead of using global variables.
- **Axios:** A popular JavaScript library for making HTTP requests (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) from the browser to a REST API.
- **Blueprint (Flask):** A way to organize related Flask routes (such as all `/tasks` endpoints) into separate modules.
- **CORS (Cross-Origin Resource Sharing):** A browser security mechanism that blocks a webpage on one origin (`http://localhost:5173`) from calling an API on another origin (`http://localhost:5000`) unless the server explicitly permits it.
- **Composable (Vue):** A reusable JavaScript function (`useTaskForm`, `useDebounce`) using Vue's Composition API (`ref`, `computed`, `watch`) to share stateful logic across components.
- **CRUD:** Create, Read, Update, and Delete—the four foundational operations of persistent storage.
- **Database Migration:** A versioned script (managed by Alembic / `Flask-Migrate`) that safely updates database tables without losing existing rows.
- **Environment Variable (`.env`):** Configuration stored outside source code (such as `SECRET_KEY` or `DATABASE_URL`) so different environments stay secure and configurable.
- **Gunicorn:** A production-ready Python WSGI server that runs Flask efficiently with multiple worker processes.
- **ORM (Object-Relational Mapping):** A tool like SQLAlchemy that lets you work with database rows as Python objects instead of writing raw SQL queries everywhere.
- **Pinia:** The official centralized state management library for Vue 3, used to share state (`tasks`, `stats`) cleanly between pages.
- **Props & Emits:** Vue's component communication pattern—parents pass data *down* via `props`, and children send events *up* via `emits`.
- **REST (Representational State Transfer):** An architectural style for APIs where URLs identify resources (`/api/v1/tasks/5`) and HTTP methods specify actions (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`).
- **SPA (Single-Page Application):** A web app where the browser loads one `index.html` shell and Vue Router swaps views dynamically without full-page reloads.
- **Virtual Environment (`venv`):** An isolated directory holding a project's Python interpreter and packages so different Python projects do not conflict.
- **Vite:** A fast modern frontend build tool that provides instant hot-reloading during development and bundles optimized assets for production.
