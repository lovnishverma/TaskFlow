# System Architecture

TaskFlow follows a **decoupled client-server architecture**. The Vue.js frontend and Python Flask backend are two independent applications that communicate exclusively via JSON over HTTP.

## High-Level System Architecture

```mermaid
flowchart LR
    User["User Browser"] -->|"1. Loads HTML/JS/CSS"| Vue["Vue.js 3 SPA (Vite / Nginx)"]
    Vue -->|"2. Calls taskService"| Axios["Axios HTTP Client"]
    Axios -->|"3. REST JSON (/api/v1/*)"| Flask["Flask REST API (Routes & Marshmallow)"]
    Flask -->|"4. Business Logic"| Service["Service Layer (task_service.py)"]
    Service -->|"5. ORM Queries"| SQLAlchemy["SQLAlchemy ORM"]
    SQLAlchemy -->|"6. SQL"| DB[("SQLite (Dev) / PostgreSQL (Prod)")]
```

## Why Separate Frontend and Backend?

1. **Clear Separation of Concerns:** Vue focuses solely on user experience, layout, and state; Flask focuses solely on validation, business rules, security, and data persistence.
2. **Independent Scaling & Deployment:** You can host the static Vue bundle on a CDN or Nginx while running the Flask API behind Gunicorn.
3. **Reusable API:** Because Flask exposes pure JSON endpoints (`/api/v1/tasks`), the exact same backend could power a mobile app or CLI tool in the future.

## API Request Lifecycle

Here is what happens step-by-step when a user creates a new task:

```mermaid
sequenceDiagram
    actor User
    participant Form as TaskForm.vue
    participant Store as taskStore (Pinia)
    participant Axios as taskService / api.js
    participant Route as Flask Route (/api/v1/tasks)
    participant Schema as Marshmallow Schema
    participant Service as task_service.py
    participant DB as SQLAlchemy / Database

    User->>Form: Submits task form
    Form->>Form: Client-side validation (useTaskForm)
    Form->>Store: createTask(payload)
    Store->>Axios: POST /api/v1/tasks
    Axios->>Route: HTTP POST JSON
    Route->>Schema: TaskCreateSchema.load(payload)
    alt Invalid input
        Schema-->>Route: Raises ValidationError
        Route-->>Axios: 400 Bad Request JSON
        Axios-->>Store: Normalized Error
        Store-->>Form: Displays field errors
    else Valid input
        Schema-->>Route: Cleaned dictionary
        Route->>Service: create_task(validated_data)
        Service->>DB: INSERT INTO tasks
        DB-->>Service: Saved Task row
        Service-->>Route: Task instance
        Route-->>Axios: 201 Created JSON
        Axios-->>Store: New task object
        Store->>Store: Refreshes dashboard stats
        Store-->>User: Toast success + redirect
    end
```

## Directory Separation

- **`backend/`** contains all Python/Flask code, database models, Alembic migrations, and `pytest` suites.
- **`frontend/`** contains all Vue 3 components, Pinia stores, Axios services, styles, and `Vitest` suites.
- **`docs/`** contains standalone educational guides explaining every layer.
