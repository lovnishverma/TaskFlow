# REST API Reference (`/api/v1`)

Base URL in local development: `http://localhost:5000/api/v1`

Every JSON response uses a predictable envelope:

- **Success:** `{ "success": true, "data": ..., "message": "...", "meta": ... }`
- **Error:** `{ "success": false, "error": { "code": "...", "message": "...", "details": ... } }`

---

## Endpoints Summary

| Method | Path | Description | Success Code |
| --- | --- | --- | --- |
| `GET` | `/health` | Check API & database status | `200 OK` |
| `GET` | `/tasks` | List tasks (filter, search, sort, paginate) | `200 OK` |
| `GET` | `/tasks/stats` | Get dashboard statistics | `200 OK` |
| `GET` | `/tasks/<id>` | Get one task by ID | `200 OK` |
| `POST` | `/tasks` | Create a new task | `201 Created` |
| `PUT` | `/tasks/<id>` | Full update of an existing task | `200 OK` |
| `PATCH` | `/tasks/<id>` | Partial update of an existing task | `200 OK` |
| `DELETE` | `/tasks/<id>` | Delete a task permanently | `204 No Content` |

---

## 1. Health Check

### `GET /api/v1/health`

**Example Request**

```bash
curl http://localhost:5000/api/v1/health
```

**Response (`200 OK`)**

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

---

## 2. List Tasks

### `GET /api/v1/tasks`

**Query Parameters**

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `status` | string | — | Filter by `pending` or `completed` |
| `priority` | string | — | Filter by `low`, `medium`, or `high` |
| `search` | string | — | Case-insensitive search on task `title` |
| `sort_by` | string | `created_at` | One of `created_at`, `updated_at`, `due_date`, `priority`, `title` |
| `order` | string | `desc` | `asc` or `desc` |
| `page` | integer | `1` | Page number (`>= 1`) |
| `per_page` | integer | `10` | Items per page (`1` to `100`) |

**Example Request**

```bash
curl "http://localhost:5000/api/v1/tasks?status=pending&priority=high&page=1&per_page=5"
```

**Response (`200 OK`)**

```json
{
  "success": true,
  "data": [
    {
      "id": 3,
      "title": "Test REST API endpoints with curl or Postman",
      "description": "Send GET, POST, PATCH, and DELETE requests to /api/v1/tasks.",
      "status": "pending",
      "priority": "high",
      "due_date": "2026-12-03",
      "created_at": "2026-12-04T11:20:00+00:00",
      "updated_at": "2026-12-04T11:20:00+00:00"
    }
  ],
  "meta": {
    "pagination": {
      "page": 1,
      "per_page": 5,
      "total": 1,
      "pages": 1,
      "has_next": false,
      "has_prev": false
    }
  }
}
```

---

## 3. Get Dashboard Statistics

### `GET /api/v1/tasks/stats`

**Example Request**

```bash
curl http://localhost:5000/api/v1/tasks/stats
```

**Response (`200 OK`)**

```json
{
  "success": true,
  "data": {
    "total": 10,
    "pending": 7,
    "completed": 3,
    "overdue": 1,
    "due_today": 1,
    "completion_rate": 30.0,
    "by_status": {
      "pending": 7,
      "completed": 3
    },
    "by_priority": {
      "high": 4,
      "medium": 3,
      "low": 3
    }
  }
}
```

---

## 4. Get Single Task

### `GET /api/v1/tasks/<id>`

**Example Request**

```bash
curl http://localhost:5000/api/v1/tasks/1
```

**Response (`404 Not Found` if missing)**

```json
{
  "success": false,
  "error": {
    "code": "NOT_FOUND",
    "message": "Task with id 999 was not found."
  }
}
```

---

## 5. Create Task

### `POST /api/v1/tasks`

**Request Body**

| Field | Type | Required | Rules |
| --- | --- | --- | --- |
| `title` | string | Yes | 1–150 characters (trimmed) |
| `description` | string | No | Up to 2000 characters |
| `priority` | string | No | `low`, `medium` (default), or `high` |
| `status` | string | No | `pending` (default) or `completed` |
| `due_date` | string / null | No | `YYYY-MM-DD` ISO date or `null` |

**Example Request**

```bash
curl -X POST http://localhost:5000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Build Vue TaskCard component",
    "description": "Add status toggle and delete confirmation",
    "priority": "high",
    "due_date": "2027-01-20"
  }'
```

**Response (`201 Created`)**

```json
{
  "success": true,
  "data": {
    "id": 11,
    "title": "Build Vue TaskCard component",
    "description": "Add status toggle and delete confirmation",
    "status": "pending",
    "priority": "high",
    "due_date": "2027-01-20",
    "created_at": "2026-12-04T11:25:00+00:00",
    "updated_at": "2026-12-04T11:25:00+00:00"
  },
  "message": "Task created successfully."
}
```

**Validation Error Response (`400 Bad Request`)**

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data. Please check the highlighted fields.",
    "details": {
      "title": ["Title must be between 1 and 150 characters."]
    }
  }
}
```

---

## 6. Replace Task (`PUT`)

### `PUT /api/v1/tasks/<id>`

Replaces all editable fields (`title`, `description`, `status`, `priority`, `due_date`).

```bash
curl -X PUT http://localhost:5000/api/v1/tasks/11 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Build Vue TaskCard component",
    "description": "Completed with Vitest unit tests",
    "status": "completed",
    "priority": "medium",
    "due_date": null
  }'
```

Returns `200 OK` with the updated task JSON.

---

## 7. Partially Update Task (`PATCH`)

### `PATCH /api/v1/tasks/<id>`

Updates only the fields supplied in the JSON body (ideal for toggling completion status).

```bash
curl -X PATCH http://localhost:5000/api/v1/tasks/11 \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

Returns `200 OK` with the updated task JSON, or `400 Bad Request` if the body is empty.

---

## 8. Delete Task

### `DELETE /api/v1/tasks/<id>`

```bash
curl -i -X DELETE http://localhost:5000/api/v1/tasks/11
```

Returns `204 No Content` with an empty response body on success, or `404 Not Found` if the task does not exist.

---

## Common HTTP Status Codes Used

- `200 OK` – Successful read or update.
- `201 Created` – New task created.
- `204 No Content` – Task deleted; nothing to return in the body.
- `400 Bad Request` – Malformed JSON or failed Marshmallow validation.
- `404 Not Found` – Unknown URL or task ID does not exist.
- `500 Internal Server Error` – Unexpected server/database error (safe generic message returned).
