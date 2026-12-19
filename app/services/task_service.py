from sqlalchemy.orm import Session

from app.core.exceptions import TaskNotFoundError
from app.repositories.task_repository import TaskRepository


class TaskService:
    def __init__(self, session: Session):
        self.repository = TaskRepository(session)

    def list_tasks(self) -> list:
        return self.repository.list()

    def get_task(self, task_id: int):
        task = self.repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    def create_task(self, title: str, description: str):
        return self.repository.create(title, description)

    def update_task(self, task_id: int, changes: dict):
        task = self.repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return self.repository.update(task, changes)

    def delete_task(self, task_id: int) -> None:
        task = self.repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        self.repository.delete(task)
