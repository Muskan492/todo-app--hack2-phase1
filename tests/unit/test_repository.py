"""Unit tests for InMemoryTaskRepository."""

import pytest

from src.todo.repository import InMemoryTaskRepository


class TestInMemoryTaskRepository:
    """Tests for the InMemoryTaskRepository class."""

    def test_repository_starts_empty(self) -> None:
        """New repository has no tasks."""
        repo = InMemoryTaskRepository()
        assert repo.get_all() == []

    def test_add_task_returns_task_with_id(self) -> None:
        """Adding a task returns a Task with auto-generated ID."""
        repo = InMemoryTaskRepository()
        task = repo.add("Buy groceries")

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.completed is False

    def test_add_multiple_tasks_sequential_ids(self) -> None:
        """Tasks get sequential IDs starting from 1."""
        repo = InMemoryTaskRepository()
        task1 = repo.add("Task 1")
        task2 = repo.add("Task 2")
        task3 = repo.add("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_get_existing_task_returns_task(self) -> None:
        """Getting an existing task returns the Task object."""
        repo = InMemoryTaskRepository()
        added = repo.add("Test task")
        retrieved = repo.get(added.id)

        assert retrieved is not None
        assert retrieved.id == added.id
        assert retrieved.title == added.title

    def test_get_nonexistent_task_returns_none(self) -> None:
        """Getting a non-existent task returns None."""
        repo = InMemoryTaskRepository()
        result = repo.get(999)
        assert result is None

    def test_get_all_returns_copy(self) -> None:
        """get_all returns a copy, not a reference to internal storage."""
        repo = InMemoryTaskRepository()
        repo.add("Task 1")

        result1 = repo.get_all()
        result2 = repo.get_all()

        assert result1 is not result2
        assert result1 == result2

    def test_get_all_returns_tasks_in_order(self) -> None:
        """get_all returns tasks in insertion order."""
        repo = InMemoryTaskRepository()
        repo.add("First")
        repo.add("Second")
        repo.add("Third")

        tasks = repo.get_all()
        assert [t.title for t in tasks] == ["First", "Second", "Third"]

    def test_update_modifies_task(self) -> None:
        """Updating a task modifies it in the repository."""
        repo = InMemoryTaskRepository()
        task = repo.add("Original title")

        task.title = "Updated title"
        task.completed = True
        repo.update(task)

        retrieved = repo.get(task.id)
        assert retrieved is not None
        assert retrieved.title == "Updated title"
        assert retrieved.completed is True

    def test_delete_removes_task(self) -> None:
        """Deleting a task removes it from the repository."""
        repo = InMemoryTaskRepository()
        task = repo.add("Task to delete")

        result = repo.delete(task.id)

        assert result is True
        assert repo.get(task.id) is None

    def test_delete_nonexistent_returns_false(self) -> None:
        """Deleting a non-existent task returns False."""
        repo = InMemoryTaskRepository()
        result = repo.delete(999)
        assert result is False

    def test_ids_not_reused_after_delete(self) -> None:
        """IDs are never reused after deletion."""
        repo = InMemoryTaskRepository()
        task1 = repo.add("Task 1")
        task2 = repo.add("Task 2")
        repo.delete(task1.id)

        task3 = repo.add("Task 3")

        assert task3.id == 3  # Not 1
        assert repo.get(1) is None

    def test_delete_middle_task(self) -> None:
        """Deleting a task from the middle preserves order."""
        repo = InMemoryTaskRepository()
        repo.add("First")
        task2 = repo.add("Second")
        repo.add("Third")

        repo.delete(task2.id)

        tasks = repo.get_all()
        assert len(tasks) == 2
        assert [t.title for t in tasks] == ["First", "Third"]
