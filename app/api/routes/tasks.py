from typing import Annotated

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.connection import get_db
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate
from app.services.task_service import TaskService


router = APIRouter(prefix="/tasks", tags=["tasks"])
DbSession = Annotated[AsyncSession, Depends(get_db)]
Limit = Annotated[int, Query(ge=1, le=1000)]
Offset = Annotated[int, Query(ge=0)]


@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(payload: TaskCreate, db: DbSession):
    service = TaskService(db)
    return await service.create_task(payload.title, payload.description)


@router.get("", response_model=list[TaskRead])
async def list_tasks(
    db: DbSession,
    limit: Limit = 100,
    offset: Offset = 0,
    completed: bool | None = None,
):
    return await TaskService(db).list_tasks(limit, offset, completed)


@router.get("/{task_id}", response_model=TaskRead)
async def get_task(task_id: int, db: DbSession):
    return await TaskService(db).get_task(task_id)


@router.put("/{task_id}", response_model=TaskRead)
async def update_task(task_id: int, payload: TaskUpdate, db: DbSession):
    changes = payload.model_dump(exclude_unset=True)
    return await TaskService(db).update_task(task_id, changes)


@router.patch("/{task_id}", response_model=TaskRead)
async def patch_task(task_id: int, payload: TaskUpdate, db: DbSession):
    changes = payload.model_dump(exclude_unset=True)
    return await TaskService(db).update_task(task_id, changes)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int, db: DbSession):
    await TaskService(db).delete_task(task_id)
