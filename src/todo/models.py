"""Domain models and exceptions for the Todo application.

This module contains the core domain entities and custom exceptions.
No external dependencies - uses only Python standard library.
"""

from dataclasses import dataclass, field
from datetime import datetime


class TodoAppError(Exception):
    """Base exception for Todo application."""
    pass


class TaskNotFoundError(TodoAppError):
    """Raised when a task with the specified ID does not exist."""

    def __init__(self, task_id: int) -> None:
        self.task_id = task_id
        super().__init__(f"Task not found with ID: {task_id}")


class ValidationError(TodoAppError):
    """Raised when input validation fails."""
    pass


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique identifier for the task (positive integer).
        title: The task description (1-200 characters).
        completed: Whether the task is complete (default: False).
        created_at: Timestamp when the task was created (auto-generated).
    """
    id: int
    title: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
