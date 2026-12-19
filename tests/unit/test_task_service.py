from unittest.mock import Mock

import pytest

from app.core.exceptions import TaskNotFoundError
from app.services.task_service import TaskService


def test_create_task_uses_repository():
    service = TaskService(Mock())
    service.repository = Mock()
    service.repository.create.return_value = "created"

    result = service.create_task("Write report", "Quarterly report")

    service.repository.create.assert_called_once_with("Write report", "Quarterly report")
    assert result == "created"


def test_get_task_not_found():
    service = TaskService(Mock())
    service.repository = Mock()
    service.repository.get.return_value = None

    with pytest.raises(TaskNotFoundError):
        service.get_task(99)
