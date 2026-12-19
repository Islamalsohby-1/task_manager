class TaskManagerError(Exception):
    def __init__(self, message: str, status_code: int = 400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


class TaskNotFoundError(TaskManagerError):
    def __init__(self, task_id: int):
        super().__init__(f"Task {task_id} was not found", status_code=404)
        self.task_id = task_id
