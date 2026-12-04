"""Business logic and database operations for tasks.

Why this file exists:
    In a layered architecture, route handlers should only deal with HTTP
    requests and responses. Putting database queries and business rules in
    this service layer makes the logic easier to test, reuse (for example,
    from CLI scripts), and maintain as the project grows.
"""

from datetime import date

from sqlalchemy import case, func

from app.errors.exceptions import ResourceNotFoundError
from app.extensions import db
from app.models.task import Task


def list_tasks(filters: dict) -> tuple[list[Task], dict]:
    """Return a paginated list of tasks matching filter, search, and sort criteria."""
    query = Task.query

    if filters.get("status"):
        query = query.filter(Task.status == filters["status"])

    if filters.get("priority"):
        query = query.filter(Task.priority == filters["priority"])

    if filters.get("search"):
        search_term = f"%{filters['search']}%"
        query = query.filter(Task.title.ilike(search_term))

    sort_by = filters.get("sort_by", "created_at")
    order = filters.get("order", "desc")

    if sort_by == "priority":
        # Map priority names to numeric rank so sorting follows logical importance.
        priority_rank = case(
            {"low": 1, "medium": 2, "high": 3},
            value=Task.priority,
            else_=0,
        )
        sort_column = priority_rank.asc() if order == "asc" else priority_rank.desc()
        query = query.order_by(sort_column, Task.created_at.desc())
    elif sort_by == "due_date":
        # Keep tasks without a due_date at the bottom regardless of sort direction.
        null_order = Task.due_date.is_(None).asc()
        date_order = Task.due_date.asc() if order == "asc" else Task.due_date.desc()
        query = query.order_by(null_order, date_order, Task.created_at.desc())
    elif sort_by == "title":
        title_col = func.lower(Task.title)
        sort_column = title_col.asc() if order == "asc" else title_col.desc()
        query = query.order_by(sort_column)
    else:
        column = getattr(Task, sort_by, Task.created_at)
        sort_column = column.asc() if order == "asc" else column.desc()
        query = query.order_by(sort_column, Task.id.desc())

    page = filters.get("page", 1)
    per_page = filters.get("per_page", 10)

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)

    meta = {
        "page": pagination.page,
        "per_page": pagination.per_page,
        "total": pagination.total,
        "pages": pagination.pages,
        "has_next": pagination.has_next,
        "has_prev": pagination.has_prev,
    }
    return pagination.items, meta


def get_task_by_id(task_id: int) -> Task:
    """Fetch a single task by primary key or raise ResourceNotFoundError."""
    task = db.session.get(Task, task_id)
    if task is None:
        raise ResourceNotFoundError(f"Task with id {task_id} was not found.")
    return task


def create_task(data: dict) -> Task:
    """Create and persist a new task record."""
    task = Task(
        title=data["title"],
        description=data.get("description") or "",
        status=data.get("status", "pending"),
        priority=data.get("priority", "medium"),
        due_date=data.get("due_date"),
    )
    db.session.add(task)
    db.session.commit()
    return task


def update_task(task_id: int, data: dict, partial: bool = False) -> Task:
    """Update an existing task record (full PUT or partial PATCH)."""
    task = get_task_by_id(task_id)

    if not partial:
        task.title = data["title"]
        task.description = data.get("description") or ""
        task.status = data["status"]
        task.priority = data["priority"]
        task.due_date = data.get("due_date")
    else:
        if "title" in data:
            task.title = data["title"]
        if "description" in data:
            task.description = data["description"] or ""
        if "status" in data:
            task.status = data["status"]
        if "priority" in data:
            task.priority = data["priority"]
        if "due_date" in data:
            task.due_date = data["due_date"]

    db.session.commit()
    return task


def delete_task(task_id: int) -> None:
    """Delete an existing task record permanently."""
    task = get_task_by_id(task_id)
    db.session.delete(task)
    db.session.commit()


def get_task_stats() -> dict:
    """Compute summary statistics across all tasks for the dashboard."""
    today = date.today()

    total = db.session.query(func.count(Task.id)).scalar() or 0
    pending = db.session.query(func.count(Task.id)).filter(Task.status == "pending").scalar() or 0
    completed = (
        db.session.query(func.count(Task.id)).filter(Task.status == "completed").scalar() or 0
    )
    overdue = (
        db.session.query(func.count(Task.id))
        .filter(
            Task.status == "pending",
            Task.due_date.isnot(None),
            Task.due_date < today,
        )
        .scalar()
        or 0
    )
    due_today = (
        db.session.query(func.count(Task.id))
        .filter(
            Task.status == "pending",
            Task.due_date == today,
        )
        .scalar()
        or 0
    )

    priority_rows = (
        db.session.query(Task.priority, func.count(Task.id)).group_by(Task.priority).all()
    )
    by_priority = {"high": 0, "medium": 0, "low": 0}
    for priority_name, count in priority_rows:
        if priority_name in by_priority:
            by_priority[priority_name] = count

    completion_rate = round((completed / total) * 100, 1) if total > 0 else 0.0

    return {
        "total": total,
        "pending": pending,
        "completed": completed,
        "overdue": overdue,
        "due_today": due_today,
        "completion_rate": completion_rate,
        "by_status": {
            "pending": pending,
            "completed": completed,
        },
        "by_priority": by_priority,
    }
