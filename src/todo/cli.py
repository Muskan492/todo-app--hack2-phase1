"""Command-line interface for the Todo application.

This module provides the presentation layer with a menu-driven interface.
Handles user input/output and delegates operations to the service layer.
"""

from typing import List

from .models import Task, TaskNotFoundError, ValidationError
from .service import TaskService


class TodoCLI:
    """Menu-driven command-line interface for task management."""

    MENU_OPTIONS = {
        1: "Add Task",
        2: "View Tasks",
        3: "Update Task",
        4: "Delete Task",
        5: "Mark Task Complete",
        6: "Mark Task Incomplete",
        7: "Exit",
    }

    def __init__(self, service: TaskService) -> None:
        """Initialize the CLI with a task service.

        Args:
            service: The task service for business operations.
        """
        self._service = service

    def run(self) -> None:
        """Run the main application loop."""
        try:
            while True:
                self._display_menu()
                choice = self._get_menu_choice()
                if choice is None:
                    continue
                if not self._handle_choice(choice):
                    break
        except KeyboardInterrupt:
            print("\n\nGoodbye!")

    def _display_menu(self) -> None:
        """Display the main menu."""
        print()
        print("=" * 30)
        print("    TODO LIST APPLICATION")
        print("=" * 30)
        print()
        for num, label in self.MENU_OPTIONS.items():
            print(f"{num}. {label}")
        print()

    def _get_menu_choice(self) -> int | None:
        """Get and validate the user's menu choice.

        Returns:
            The valid menu choice (1-7) or None if invalid.
        """
        try:
            choice = int(input("Enter your choice (1-7): "))
            if choice < 1 or choice > 7:
                print("Invalid choice. Please enter a number between 1 and 7.")
                return None
            return choice
        except ValueError:
            print("Invalid input. Please enter a number.")
            return None

    def _get_task_id(self) -> int | None:
        """Get and validate a task ID from user input.

        Returns:
            The valid task ID or None if invalid.
        """
        try:
            return int(input("Enter task ID: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            return None

    def _get_task_title(self, prompt: str = "Enter task title: ") -> str:
        """Get a task title from user input.

        Args:
            prompt: The input prompt to display.

        Returns:
            The raw user input (validation is in service layer).
        """
        return input(prompt)

    def _handle_choice(self, choice: int) -> bool:
        """Handle a menu choice.

        Args:
            choice: The user's menu selection (1-7).

        Returns:
            True to continue the loop, False to exit.
        """
        handlers = {
            1: self._handle_add_task,
            2: self._handle_view_tasks,
            3: self._handle_update_task,
            4: self._handle_delete_task,
            5: self._handle_mark_complete,
            6: self._handle_mark_incomplete,
            7: self._handle_exit,
        }

        handler = handlers.get(choice)
        if handler:
            return handler()
        return True

    def _handle_add_task(self) -> bool:
        """Handle the Add Task menu option."""
        title = self._get_task_title()
        try:
            task = self._service.add_task(title)
            print(f"Task added successfully (ID: {task.id})")
        except ValidationError as e:
            print(f"Error: {e}")
        return True

    def _handle_view_tasks(self) -> bool:
        """Handle the View Tasks menu option."""
        tasks = self._service.get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return True

        self._display_task_table(tasks)
        return True

    def _display_task_table(self, tasks: List[Task]) -> None:
        """Display tasks in a formatted table.

        Args:
            tasks: The list of tasks to display.
        """
        print()
        print(f"{'ID':<4} | {'Status':<6} | {'Title':<30} | {'Created':<19}")
        print("-" * 4 + "-+-" + "-" * 6 + "-+-" + "-" * 30 + "-+-" + "-" * 19)
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            title = task.title[:30] if len(task.title) <= 30 else task.title[:27] + "..."
            created = task.created_at.strftime("%Y-%m-%d %H:%M")
            print(f"{task.id:<4} | {status:<6} | {title:<30} | {created:<19}")

    def _handle_update_task(self) -> bool:
        """Handle the Update Task menu option."""
        task_id = self._get_task_id()
        if task_id is None:
            return True

        try:
            self._service.get_task(task_id)
        except TaskNotFoundError as e:
            print(f"Error: {e}")
            return True

        title = self._get_task_title("Enter new title: ")
        try:
            self._service.update_task(task_id, title)
            print(f"Task {task_id} updated successfully")
        except ValidationError as e:
            print(f"Error: {e}")
        except TaskNotFoundError as e:
            print(f"Error: {e}")
        return True

    def _handle_delete_task(self) -> bool:
        """Handle the Delete Task menu option."""
        task_id = self._get_task_id()
        if task_id is None:
            return True

        try:
            self._service.delete_task(task_id)
            print(f"Task {task_id} deleted successfully")
        except TaskNotFoundError as e:
            print(f"Error: {e}")
        return True

    def _handle_mark_complete(self) -> bool:
        """Handle the Mark Task Complete menu option."""
        task_id = self._get_task_id()
        if task_id is None:
            return True

        try:
            task, changed = self._service.mark_complete(task_id)
            if changed:
                print(f"Task {task_id} marked as complete")
            else:
                print(f"Task {task_id} is already complete")
        except TaskNotFoundError as e:
            print(f"Error: {e}")
        return True

    def _handle_mark_incomplete(self) -> bool:
        """Handle the Mark Task Incomplete menu option."""
        task_id = self._get_task_id()
        if task_id is None:
            return True

        try:
            task, changed = self._service.mark_incomplete(task_id)
            if changed:
                print(f"Task {task_id} marked as incomplete")
            else:
                print(f"Task {task_id} is already incomplete")
        except TaskNotFoundError as e:
            print(f"Error: {e}")
        return True

    def _handle_exit(self) -> bool:
        """Handle the Exit menu option."""
        tasks = self._service.get_all_tasks()
        if tasks:
            print("Warning: All data will be lost when you exit.")
        print("Goodbye!")
        return False
