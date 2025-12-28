"""Unit tests for domain models and exceptions."""

from datetime import datetime

import pytest

from src.todo.models import (
    Task,
    TodoAppError,
    TaskNotFoundError,
    ValidationError,
)


class TestTask:
    """Tests for the Task dataclass."""

    def test_task_creation_with_all_fields(self) -> None:
        """Task can be created with explicit values for all fields."""
        created = datetime(2025, 12, 27, 10, 30, 0)
        task = Task(id=1, title="Buy groceries", completed=True, created_at=created)

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.completed is True
        assert task.created_at == created

    def test_task_default_completed_is_false(self) -> None:
        """Task completed field defaults to False."""
        task = Task(id=1, title="Test task")

        assert task.completed is False

    def test_task_default_created_at_is_auto_generated(self) -> None:
        """Task created_at field auto-generates current datetime."""
        before = datetime.now()
        task = Task(id=1, title="Test task")
        after = datetime.now()

        assert before <= task.created_at <= after

    def test_task_title_can_be_any_string(self) -> None:
        """Task accepts any string as title (validation is in service layer)."""
        task = Task(id=1, title="A" * 200)
        assert len(task.title) == 200


class TestExceptions:
    """Tests for custom exception classes."""

    def test_todo_app_error_is_base_exception(self) -> None:
        """TodoAppError is a proper Exception subclass."""
        error = TodoAppError("Test error")
        assert isinstance(error, Exception)
        assert str(error) == "Test error"

    def test_task_not_found_error_inherits_from_base(self) -> None:
        """TaskNotFoundError inherits from TodoAppError."""
        error = TaskNotFoundError(42)
        assert isinstance(error, TodoAppError)
        assert isinstance(error, Exception)

    def test_task_not_found_error_message_format(self) -> None:
        """TaskNotFoundError formats message with task ID."""
        error = TaskNotFoundError(99)
        assert str(error) == "Task not found with ID: 99"
        assert error.task_id == 99

    def test_validation_error_inherits_from_base(self) -> None:
        """ValidationError inherits from TodoAppError."""
        error = ValidationError("Invalid input")
        assert isinstance(error, TodoAppError)
        assert isinstance(error, Exception)
        assert str(error) == "Invalid input"
