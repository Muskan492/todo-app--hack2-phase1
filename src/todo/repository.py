"""In-memory repository for task storage.

This module provides the infrastructure layer for storing tasks in memory.
No persistence - data is lost when the application exits.
"""

from datetime import datetime
from typing import List, Optional

from .models import Task


class InMemoryTaskRepository:
    """In-memory storage for tasks with sequential ID generation.

    IDs are sequential starting from 1 and are never reused after deletion.
    """

    def __init__(self) -> None:
        """Initialize empty repository with ID counter starting at 1."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, title: str) -> Task:
        """Create a new task with the given title.

        Args:
            title: The task title (should be pre-validated).

        Returns:
            The newly created Task with auto-generated ID and timestamp.
        """
        task = Task(
            id=self._next_id,
            title=title,
            completed=False,
            created_at=datetime.now()
        )
        self._next_id += 1
        self._tasks.append(task)
        return task

    def get(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all(self) -> List[Task]:
        """Get all tasks in the repository.

        Returns:
            A copy of the task list (not a reference to internal storage).
        """
        return list(self._tasks)

    def update(self, task: Task) -> Task:
        """Update an existing task in the repository.

        Args:
            task: The task with updated values.

        Returns:
            The updated task.

        Note:
            The caller is responsible for ensuring the task exists.
        """
        for i, existing in enumerate(self._tasks):
            if existing.id == task.id:
                self._tasks[i] = task
                return task
        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The unique identifier of the task to delete.

        Returns:
            True if the task was found and deleted, False otherwise.
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False
