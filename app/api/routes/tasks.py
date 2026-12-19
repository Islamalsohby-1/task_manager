from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate
from app.services.task_service import TaskService


router = APIRouter(prefix="/tasks", tags=["tasks"])
DbSession = Annotated[Session, Depends(get_db)]


@router.post("", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, db: DbSession):
    service = TaskService(db)
    return service.create_task(payload.title, payload.description)


@router.get("", response_model=list[TaskRead])
def list_tasks(db: DbSession):
    return TaskService(db).list_tasks()


@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: int, db: DbSession):
    return TaskService(db).get_task(task_id)


@router.put("/{task_id}", response_model=TaskRead)
def update_task(task_id: int, payload: TaskUpdate, db: DbSession):
    changes = payload.model_dump(exclude_unset=True)
    return TaskService(db).update_task(task_id, changes)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: DbSession):
    TaskService(db).delete_task(task_id)
