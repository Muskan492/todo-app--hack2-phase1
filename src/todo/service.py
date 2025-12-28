"""Application service layer for task management.

This module contains the business logic for task operations.
All validation and business rules are enforced here.
"""

from typing import List, Tuple

from .models import Task, TaskNotFoundError, ValidationError
from .repository import InMemoryTaskRepository


class TaskService:
    """Service class for managing tasks.

    Handles business logic including validation and delegates
    storage operations to the repository.
    """

    MAX_TITLE_LENGTH = 200

    def __init__(self, repository: InMemoryTaskRepository) -> None:
        """Initialize the service with a repository.

        Args:
            repository: The task repository for storage operations.
        """
        self._repository = repository

    def _validate_title(self, title: str) -> str:
        """Validate and normalize a task title.

        Args:
            title: The raw title input.

        Returns:
            The trimmed title if valid.

        Raises:
            ValidationError: If the title is empty or too long.
        """
        title = title.strip()
        if not title:
            raise ValidationError("Task title cannot be empty")
        if len(title) > self.MAX_TITLE_LENGTH:
            raise ValidationError(
                f"Task title cannot exceed {self.MAX_TITLE_LENGTH} characters"
            )
        return title

    def add_task(self, title: str) -> Task:
        """Add a new task with the given title.

        Args:
            title: The task title.

        Returns:
            The newly created Task.

        Raises:
            ValidationError: If the title is invalid.
        """
        validated_title = self._validate_title(title)
        return self._repository.add(validated_title)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks.

        Returns:
            List of all tasks in the repository.
        """
        return self._repository.get_all()

    def get_task(self, task_id: int) -> Task:
        """Get a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task if found.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self._repository.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    def update_task(self, task_id: int, title: str) -> Task:
        """Update a task's title.

        Args:
            task_id: The unique identifier of the task.
            title: The new title for the task.

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
            ValidationError: If the new title is invalid.
        """
        task = self.get_task(task_id)
        validated_title = self._validate_title(title)
        task.title = validated_title
        return self._repository.update(task)

    def delete_task(self, task_id: int) -> None:
        """Delete a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task(task_id)
        self._repository.delete(task.id)

    def mark_complete(self, task_id: int) -> Tuple[Task, bool]:
        """Mark a task as complete.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            A tuple of (Task, changed) where changed indicates if
            the status actually changed (False if already complete).

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task(task_id)
        if task.completed:
            return task, False
        task.completed = True
        self._repository.update(task)
        return task, True

    def mark_incomplete(self, task_id: int) -> Tuple[Task, bool]:
        """Mark a task as incomplete.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            A tuple of (Task, changed) where changed indicates if
            the status actually changed (False if already incomplete).

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.get_task(task_id)
        if not task.completed:
            return task, False
        task.completed = False
        self._repository.update(task)
        return task, True
