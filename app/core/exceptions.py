class TaskManagerError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class TaskNotFoundError(TaskManagerError):
    def __init__(self, task_id: int):
        super().__init__(f"Task {task_id} was not found")
        self.task_id = task_id
