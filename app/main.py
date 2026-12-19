from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from app.api.routes.tasks import router as tasks_router
from app.core.exceptions import TaskManagerError
from app.core.logging import configure_logging
from app.database.connection import async_engine
from app.database.models import Base


logger = configure_logging()


@asynccontextmanager
async def lifespan(application: FastAPI):
    async with async_engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    logger.info("Task Manager database initialized")
    yield


app = FastAPI(
    title="Task Manager API",
    description="Internal task management API for employees",
    version="1.0.0",
    lifespan=lifespan,
)
app.include_router(tasks_router)


@app.get("/", tags=["system"])
async def root():
    return {
        "name": "Task Manager API",
        "documentation": "/docs",
        "health": "/health",
    }


@app.get("/health", tags=["system"])
async def health():
    return {"status": "ok"}


@app.exception_handler(TaskManagerError)
async def task_manager_exception_handler(request: Request, exc: TaskManagerError):
    logger.warning("%s %s: %s", request.method, request.url.path, exc.message)
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message},
    )


@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(request: Request, exc: SQLAlchemyError):
    logger.exception("Database error for %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=503,
        content={"detail": "Database temporarily unavailable"},
    )
