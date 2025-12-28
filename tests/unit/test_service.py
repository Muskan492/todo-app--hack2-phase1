"""Unit tests for TaskService."""

import pytest

from src.todo.models import TaskNotFoundError, ValidationError
from src.todo.repository import InMemoryTaskRepository
from src.todo.service import TaskService


class TestTaskServiceAddTask:
    """Tests for TaskService.add_task() method."""

    def test_add_valid_task_returns_task_with_id(self) -> None:
        """Adding a valid task returns a Task with an ID."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        task = service.add_task("Buy groceries")

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.completed is False

    def test_add_task_trims_whitespace(self) -> None:
        """Task title is trimmed of leading/trailing whitespace."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        task = service.add_task("  Buy groceries  ")

        assert task.title == "Buy groceries"

    def test_add_empty_title_raises_validation_error(self) -> None:
        """Adding a task with empty title raises ValidationError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        with pytest.raises(ValidationError) as exc_info:
            service.add_task("")

        assert str(exc_info.value) == "Task title cannot be empty"

    def test_add_whitespace_only_title_raises_validation_error(self) -> None:
        """Adding a task with whitespace-only title raises ValidationError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        with pytest.raises(ValidationError) as exc_info:
            service.add_task("   ")

        assert str(exc_info.value) == "Task title cannot be empty"

    def test_add_title_exceeding_max_length_raises_validation_error(self) -> None:
        """Adding a task with title > 200 chars raises ValidationError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        long_title = "A" * 201

        with pytest.raises(ValidationError) as exc_info:
            service.add_task(long_title)

        assert "cannot exceed 200 characters" in str(exc_info.value)

    def test_add_title_at_max_length_succeeds(self) -> None:
        """Adding a task with exactly 200 char title succeeds."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        title = "A" * 200
        task = service.add_task(title)

        assert len(task.title) == 200


class TestTaskServiceGetAllTasks:
    """Tests for TaskService.get_all_tasks() method."""

    def test_get_all_from_empty_returns_empty_list(self) -> None:
        """Getting all tasks from empty repository returns empty list."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        result = service.get_all_tasks()

        assert result == []

    def test_get_all_returns_all_tasks_in_order(self) -> None:
        """Getting all tasks returns them in insertion order."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        service.add_task("First")
        service.add_task("Second")
        service.add_task("Third")

        result = service.get_all_tasks()

        assert len(result) == 3
        assert [t.title for t in result] == ["First", "Second", "Third"]


class TestTaskServiceGetTask:
    """Tests for TaskService.get_task() method."""

    def test_get_existing_task_returns_task(self) -> None:
        """Getting an existing task returns the Task."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        added = service.add_task("Test task")

        result = service.get_task(added.id)

        assert result.id == added.id
        assert result.title == "Test task"

    def test_get_nonexistent_task_raises_not_found_error(self) -> None:
        """Getting a non-existent task raises TaskNotFoundError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        with pytest.raises(TaskNotFoundError) as exc_info:
            service.get_task(999)

        assert exc_info.value.task_id == 999


class TestTaskServiceUpdateTask:
    """Tests for TaskService.update_task() method."""

    def test_update_existing_task_succeeds(self) -> None:
        """Updating an existing task changes its title."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        task = service.add_task("Original")

        result = service.update_task(task.id, "Updated")

        assert result.title == "Updated"
        assert service.get_task(task.id).title == "Updated"

    def test_update_nonexistent_task_raises_not_found_error(self) -> None:
        """Updating a non-existent task raises TaskNotFoundError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        with pytest.raises(TaskNotFoundError):
            service.update_task(999, "New title")

    def test_update_with_empty_title_raises_validation_error(self) -> None:
        """Updating with empty title raises ValidationError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        task = service.add_task("Original")

        with pytest.raises(ValidationError):
            service.update_task(task.id, "")

    def test_update_with_too_long_title_raises_validation_error(self) -> None:
        """Updating with title > 200 chars raises ValidationError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        task = service.add_task("Original")

        with pytest.raises(ValidationError):
            service.update_task(task.id, "A" * 201)


class TestTaskServiceDeleteTask:
    """Tests for TaskService.delete_task() method."""

    def test_delete_existing_task_succeeds(self) -> None:
        """Deleting an existing task removes it."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        task = service.add_task("To delete")

        service.delete_task(task.id)

        with pytest.raises(TaskNotFoundError):
            service.get_task(task.id)

    def test_delete_nonexistent_task_raises_not_found_error(self) -> None:
        """Deleting a non-existent task raises TaskNotFoundError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        with pytest.raises(TaskNotFoundError):
            service.delete_task(999)

    def test_deleted_task_not_in_get_all(self) -> None:
        """Deleted task does not appear in get_all results."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        task1 = service.add_task("Keep")
        task2 = service.add_task("Delete")

        service.delete_task(task2.id)

        tasks = service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Keep"


class TestTaskServiceMarkComplete:
    """Tests for TaskService.mark_complete() method."""

    def test_mark_incomplete_task_complete_succeeds(self) -> None:
        """Marking an incomplete task as complete changes its status."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        task = service.add_task("Test")

        result, changed = service.mark_complete(task.id)

        assert result.completed is True
        assert changed is True

    def test_mark_already_complete_task_returns_no_change(self) -> None:
        """Marking an already complete task returns changed=False."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        task = service.add_task("Test")
        service.mark_complete(task.id)

        result, changed = service.mark_complete(task.id)

        assert result.completed is True
        assert changed is False

    def test_mark_complete_nonexistent_raises_not_found_error(self) -> None:
        """Marking a non-existent task raises TaskNotFoundError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        with pytest.raises(TaskNotFoundError):
            service.mark_complete(999)


class TestTaskServiceMarkIncomplete:
    """Tests for TaskService.mark_incomplete() method."""

    def test_mark_complete_task_incomplete_succeeds(self) -> None:
        """Marking a complete task as incomplete changes its status."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        task = service.add_task("Test")
        service.mark_complete(task.id)

        result, changed = service.mark_incomplete(task.id)

        assert result.completed is False
        assert changed is True

    def test_mark_already_incomplete_task_returns_no_change(self) -> None:
        """Marking an already incomplete task returns changed=False."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)
        task = service.add_task("Test")

        result, changed = service.mark_incomplete(task.id)

        assert result.completed is False
        assert changed is False

    def test_mark_incomplete_nonexistent_raises_not_found_error(self) -> None:
        """Marking a non-existent task raises TaskNotFoundError."""
        repo = InMemoryTaskRepository()
        service = TaskService(repo)

        with pytest.raises(TaskNotFoundError):
            service.mark_incomplete(999)
