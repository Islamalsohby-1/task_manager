# Task Manager

Internal task management backend built with FastAPI, SQLAlchemy's async SQLite driver, and Pydantic.

## Features

- Create, list, retrieve, update, and delete employee tasks.
- Persist tasks in SQLite across application restarts.
- Use non-blocking async request and database functions.
- Validate required and blank titles.
- Return meaningful not-found and validation errors.
- Support pagination and completed-task filtering.
- Interactive Swagger/ReDoc API documentation.

## Requirements

- Python 3.11 or newer

## Installation

```bash
cd task_manager
py -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` if you need to override defaults:

```dotenv
APP_NAME="Task Manager"
DATABASE_URL="sqlite:///./tasks.db"
```

## Run

```bash
py -m uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

## API

| Method | Path | Description |
|---|---|---|
| `POST` | `/tasks` | Create a task |
| `GET` | `/tasks` | List tasks |
| `GET` | `/tasks/{task_id}` | Retrieve a task |
| `PUT` | `/tasks/{task_id}` | Update supplied task fields |
| `PATCH` | `/tasks/{task_id}` | Partially update supplied task fields |
| `DELETE` | `/tasks/{task_id}` | Delete a task |

List tasks with `?limit=100&offset=0&completed=true` (or `completed=false`). Limits are capped at 1,000.

Create/update payload examples:

```json
{
  "title": "Prepare employee briefing",
  "description": "Collect updates",
  "completed": false
}
```

`title` is required when creating and must not be blank. For updates, it may be omitted, but if supplied it must not be blank.

Missing tasks return HTTP 404 with a descriptive `detail` message. Request validation errors return HTTP 422.

## Tests

```bash
py -m pytest -q
```

The suite includes unit tests for the task service and integration tests for the HTTP API.
