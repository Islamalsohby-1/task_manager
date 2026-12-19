from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import TaskManagerError
from app.database.models import Task


class TaskRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def list(
        self,
        limit: int,
        offset: int,
        completed: bool | None,
    ) -> list[Task]:
        statement = select(Task).order_by(Task.id)
        if completed is not None:
            statement = statement.where(Task.completed.is_(completed))
        statement = statement.limit(limit).offset(offset)
        result = await self.session.execute(statement)
        return list(result.scalars().all())

    async def get(self, task_id: int) -> Task | None:
        return await self.session.get(Task, task_id)

    async def create(self, title: str, description: str) -> Task:
        task = Task(title=title, description=description)
        self.session.add(task)
        try:
            await self.session.commit()
            await self.session.refresh(task)
            return task
        except SQLAlchemyError as exc:
            await self.session.rollback()
            raise TaskManagerError("Task could not be persisted", status_code=503) from exc

    async def update(self, task: Task, changes: dict) -> Task:
        for field, value in changes.items():
            setattr(task, field, value)
        try:
            await self.session.commit()
            await self.session.refresh(task)
            return task
        except SQLAlchemyError as exc:
            await self.session.rollback()
            raise TaskManagerError("Task could not be updated", status_code=503) from exc

    async def delete(self, task: Task) -> None:
        await self.session.delete(task)
        try:
            await self.session.commit()
        except SQLAlchemyError as exc:
            await self.session.rollback()
            raise TaskManagerError("Task could not be deleted", status_code=503) from exc
