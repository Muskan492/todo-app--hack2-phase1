#!/usr/bin/env python3
"""Evolution of Todo - Phase 1: Core Console Application

Entry point for the todo list application.
Run with: python main.py
"""

from src.todo.cli import TodoCLI
from src.todo.repository import InMemoryTaskRepository
from src.todo.service import TaskService


def main() -> None:
    """Initialize and run the Todo application."""
    repository = InMemoryTaskRepository()
    service = TaskService(repository)
    cli = TodoCLI(service)
    cli.run()


if __name__ == "__main__":
    main()
