#!/usr/bin/env python3
"""Entry point for the Todo CLI application."""

import sys

from src.cli.menu import Menu
from src.services.task_repository import TaskRepository


def main() -> None:
    """Main entry point."""
    try:
        repository = TaskRepository()
        menu = Menu(repository)
        menu.run()
    except KeyboardInterrupt:
        print("\nGoodbye! Thanks for using Todo App.")
        sys.exit(0)


if __name__ == "__main__":
    main()
