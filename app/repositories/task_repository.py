from sqlalchemy.orm import Session

from app.database.models import Task


class TaskRepository:
    def __init__(self, session: Session):
        self.session = session

    def list(self) -> list[Task]:
        return self.session.query(Task).all()

    def get(self, task_id: int) -> Task | None:
        return self.session.query(Task).filter(Task.id == task_id).first()

    def create(self, title: str, description: str) -> Task:
        task = Task(title=title, description=description)
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def update(self, task: Task, changes: dict) -> Task:
        for field, value in changes.items():
            setattr(task, field, value)
        self.session.commit()
        self.session.refresh(task)
        return task

    def delete(self, task: Task) -> None:
        self.session.delete(task)
        self.session.commit()
