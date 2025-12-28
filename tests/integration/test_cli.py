"""Integration tests for the CLI application."""

from io import StringIO
from unittest.mock import patch

import pytest

from src.todo.cli import TodoCLI
from src.todo.repository import InMemoryTaskRepository
from src.todo.service import TaskService


def create_cli() -> TodoCLI:
    """Create a fresh CLI instance for testing."""
    repo = InMemoryTaskRepository()
    service = TaskService(repo)
    return TodoCLI(service)


class TestCLIAddTaskFlow:
    """Integration tests for Add Task flow."""

    def test_add_task_success(self) -> None:
        """User can add a task and see confirmation."""
        cli = create_cli()

        with patch("builtins.input", side_effect=["Buy groceries"]):
            cli._handle_add_task()

        tasks = cli._service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Buy groceries"

    def test_add_task_empty_title_shows_error(self, capsys) -> None:
        """Adding empty title shows error message."""
        cli = create_cli()

        with patch("builtins.input", return_value=""):
            cli._handle_add_task()

        captured = capsys.readouterr()
        assert "Task title cannot be empty" in captured.out


class TestCLIViewTasksFlow:
    """Integration tests for View Tasks flow."""

    def test_view_tasks_empty_shows_message(self, capsys) -> None:
        """Viewing empty task list shows 'No tasks found' message."""
        cli = create_cli()

        cli._handle_view_tasks()

        captured = capsys.readouterr()
        assert "No tasks found" in captured.out

    def test_view_tasks_shows_all_tasks(self, capsys) -> None:
        """Viewing tasks shows all added tasks."""
        cli = create_cli()
        cli._service.add_task("Task 1")
        cli._service.add_task("Task 2")

        cli._handle_view_tasks()

        captured = capsys.readouterr()
        assert "Task 1" in captured.out
        assert "Task 2" in captured.out

    def test_view_tasks_shows_completion_status(self, capsys) -> None:
        """View shows correct completion status."""
        cli = create_cli()
        cli._service.add_task("Incomplete task")
        task = cli._service.add_task("Complete task")
        cli._service.mark_complete(task.id)

        cli._handle_view_tasks()

        captured = capsys.readouterr()
        assert "[ ]" in captured.out  # Incomplete
        assert "[X]" in captured.out  # Complete


class TestCLIUpdateTaskFlow:
    """Integration tests for Update Task flow."""

    def test_update_task_success(self, capsys) -> None:
        """User can update an existing task."""
        cli = create_cli()
        task = cli._service.add_task("Original")

        with patch("builtins.input", side_effect=[str(task.id), "Updated"]):
            cli._handle_update_task()

        captured = capsys.readouterr()
        assert "updated successfully" in captured.out
        assert cli._service.get_task(task.id).title == "Updated"

    def test_update_nonexistent_task_shows_error(self, capsys) -> None:
        """Updating non-existent task shows error."""
        cli = create_cli()

        with patch("builtins.input", return_value="999"):
            cli._handle_update_task()

        captured = capsys.readouterr()
        assert "Task not found" in captured.out


class TestCLIDeleteTaskFlow:
    """Integration tests for Delete Task flow."""

    def test_delete_task_success(self, capsys) -> None:
        """User can delete an existing task."""
        cli = create_cli()
        task = cli._service.add_task("To delete")

        with patch("builtins.input", return_value=str(task.id)):
            cli._handle_delete_task()

        captured = capsys.readouterr()
        assert "deleted successfully" in captured.out
        assert len(cli._service.get_all_tasks()) == 0

    def test_delete_nonexistent_task_shows_error(self, capsys) -> None:
        """Deleting non-existent task shows error."""
        cli = create_cli()

        with patch("builtins.input", return_value="999"):
            cli._handle_delete_task()

        captured = capsys.readouterr()
        assert "Task not found" in captured.out


class TestCLIMarkCompleteFlow:
    """Integration tests for Mark Complete flow."""

    def test_mark_complete_success(self, capsys) -> None:
        """User can mark a task as complete."""
        cli = create_cli()
        task = cli._service.add_task("Test")

        with patch("builtins.input", return_value=str(task.id)):
            cli._handle_mark_complete()

        captured = capsys.readouterr()
        assert "marked as complete" in captured.out
        assert cli._service.get_task(task.id).completed is True

    def test_mark_already_complete_shows_message(self, capsys) -> None:
        """Marking already complete task shows info message."""
        cli = create_cli()
        task = cli._service.add_task("Test")
        cli._service.mark_complete(task.id)

        with patch("builtins.input", return_value=str(task.id)):
            cli._handle_mark_complete()

        captured = capsys.readouterr()
        assert "already complete" in captured.out


class TestCLIMarkIncompleteFlow:
    """Integration tests for Mark Incomplete flow."""

    def test_mark_incomplete_success(self, capsys) -> None:
        """User can mark a task as incomplete."""
        cli = create_cli()
        task = cli._service.add_task("Test")
        cli._service.mark_complete(task.id)

        with patch("builtins.input", return_value=str(task.id)):
            cli._handle_mark_incomplete()

        captured = capsys.readouterr()
        assert "marked as incomplete" in captured.out
        assert cli._service.get_task(task.id).completed is False

    def test_mark_already_incomplete_shows_message(self, capsys) -> None:
        """Marking already incomplete task shows info message."""
        cli = create_cli()
        task = cli._service.add_task("Test")

        with patch("builtins.input", return_value=str(task.id)):
            cli._handle_mark_incomplete()

        captured = capsys.readouterr()
        assert "already incomplete" in captured.out


class TestCLIExitFlow:
    """Integration tests for Exit flow."""

    def test_exit_returns_false(self) -> None:
        """Exit handler returns False to stop the loop."""
        cli = create_cli()

        result = cli._handle_exit()

        assert result is False

    def test_exit_shows_goodbye(self, capsys) -> None:
        """Exit shows goodbye message."""
        cli = create_cli()

        cli._handle_exit()

        captured = capsys.readouterr()
        assert "Goodbye" in captured.out

    def test_exit_with_tasks_shows_warning(self, capsys) -> None:
        """Exit with existing tasks shows data loss warning."""
        cli = create_cli()
        cli._service.add_task("Test task")

        cli._handle_exit()

        captured = capsys.readouterr()
        assert "data will be lost" in captured.out


class TestCLIInputValidation:
    """Integration tests for input validation."""

    def test_invalid_menu_choice_non_numeric(self, capsys) -> None:
        """Non-numeric menu input shows error."""
        cli = create_cli()

        with patch("builtins.input", return_value="abc"):
            result = cli._get_menu_choice()

        assert result is None
        captured = capsys.readouterr()
        assert "Invalid input" in captured.out

    def test_invalid_menu_choice_out_of_range(self, capsys) -> None:
        """Out of range menu choice shows error."""
        cli = create_cli()

        with patch("builtins.input", return_value="99"):
            result = cli._get_menu_choice()

        assert result is None
        captured = capsys.readouterr()
        assert "between 1 and 7" in captured.out

    def test_invalid_task_id_non_numeric(self, capsys) -> None:
        """Non-numeric task ID shows error."""
        cli = create_cli()

        with patch("builtins.input", return_value="abc"):
            result = cli._get_task_id()

        assert result is None
        captured = capsys.readouterr()
        assert "Invalid input" in captured.out


class TestCLIFullCRUDCycle:
    """Integration tests for complete CRUD workflow."""

    def test_full_crud_cycle(self, capsys) -> None:
        """Test complete create-read-update-delete cycle."""
        cli = create_cli()

        # Add
        with patch("builtins.input", return_value="Test task"):
            cli._handle_add_task()

        tasks = cli._service.get_all_tasks()
        assert len(tasks) == 1
        task_id = tasks[0].id

        # View
        cli._handle_view_tasks()
        captured = capsys.readouterr()
        assert "Test task" in captured.out

        # Update
        with patch("builtins.input", side_effect=[str(task_id), "Updated task"]):
            cli._handle_update_task()

        assert cli._service.get_task(task_id).title == "Updated task"

        # Mark complete
        with patch("builtins.input", return_value=str(task_id)):
            cli._handle_mark_complete()

        assert cli._service.get_task(task_id).completed is True

        # Mark incomplete
        with patch("builtins.input", return_value=str(task_id)):
            cli._handle_mark_incomplete()

        assert cli._service.get_task(task_id).completed is False

        # Delete
        with patch("builtins.input", return_value=str(task_id)):
            cli._handle_delete_task()

        assert len(cli._service.get_all_tasks()) == 0
