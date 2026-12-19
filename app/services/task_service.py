from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import TaskNotFoundError
from app.repositories.task_repository import TaskRepository


class TaskService:
    def __init__(self, session: AsyncSession):
        self.repository = TaskRepository(session)

    async def list_tasks(
        self,
        limit: int = 100,
        offset: int = 0,
        completed: bool | None = None,
    ) -> list:
        return await self.repository.list(limit, offset, completed)

    async def get_task(self, task_id: int):
        task = await self.repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    async def create_task(self, title: str, description: str):
        return await self.repository.create(title, description)

    async def update_task(self, task_id: int, changes: dict):
        task = await self.repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return await self.repository.update(task, changes)

    async def delete_task(self, task_id: int) -> None:
        task = await self.repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        await self.repository.delete(task)
