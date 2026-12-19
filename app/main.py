from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.routes.tasks import router as tasks_router
from app.core.exceptions import TaskManagerError
from app.core.logging import configure_logging
from app.database.connection import engine
from app.database.models import Base


logger = configure_logging()


@asynccontextmanager
async def lifespan(application: FastAPI):
    Base.metadata.create_all(bind=engine)
    logger.info("Task Manager database initialized")
    yield


app = FastAPI(
    title="Task Manager API",
    description="Internal task management API for employees",
    version="1.0.0",
    lifespan=lifespan,
)
app.include_router(tasks_router)


@app.exception_handler(TaskManagerError)
async def task_manager_exception_handler(request: Request, exc: TaskManagerError):
    logger.warning("%s %s: %s", request.method, request.url.path, exc.message)
    status_code = 404 if exc.__class__.__name__ == "TaskNotFoundError" else 400
    return JSONResponse(status_code=status_code, content={"detail": exc.message})
