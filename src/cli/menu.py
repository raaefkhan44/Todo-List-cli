"""CLI menu interface for the Todo application."""

from src.services.task_repository import TaskRepository, TaskNotFoundError, InvalidTaskError


class Menu:
    """Interactive menu-driven CLI for todo task management."""

    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def run(self) -> None:
        """Main entry point for the menu loop."""
        while True:
            self._display_main_menu()
            choice = self._get_menu_choice()
            if choice == 6:
                print("Goodbye! Thanks for using Todo App.")
                break
            self._handle_choice(choice)

    def _display_main_menu(self) -> None:
        """Display the main menu options."""
        print("\n=== Todo Application ===\n")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete/Incomplete")
        print("6. Exit\n")

    def _get_menu_choice(self) -> int:
        """Get and validate menu choice from user."""
        while True:
            try:
                choice = int(input("Enter your choice (1-6): "))
                if 1 <= choice <= 6:
                    return choice
                print("Error: Please enter a number between 1 and 6.")
            except ValueError:
                print("Error: Please enter a number between 1 and 6.")

    def _handle_choice(self, choice: int) -> None:
        """Route to appropriate handler based on menu choice."""
        handlers = {
            1: self._handle_add_task,
            2: self._handle_view_tasks,
            3: self._handle_update_task,
            4: self._handle_delete_task,
            5: self._handle_mark_complete,
        }
        handler = handlers.get(choice)
        if handler:
            handler()

    # === User Story 1: Add Task ===

    def _handle_add_task(self) -> None:
        """Handle adding a new task."""
        print("\n--- Add Task ---")
        title = input("Enter task title: ")
        description = input("Enter task description (optional): ")
        try:
            task = self.repository.add_task(title, description)
            print(f"Task created successfully! ID: {task.id}")
        except InvalidTaskError as e:
            print(f"Error: {e}")

    # === User Story 2: View Tasks ===

    def _handle_view_tasks(self) -> None:
        """Handle viewing all tasks."""
        print("\n--- Task List ---")
        tasks = self.repository.get_all()
        if not tasks:
            print("\nNo tasks yet. Add a task to get started!")
        else:
            print()
            print("ID | Status      | Title               | Description")
            print("-" * 70)
            for task in tasks:
                status = "[Complete]" if task.completed else "[Incomplete]"
                title = task.title if task.title else "(no title)"
                description = task.description if task.description else ""
                print(f"{task.id:<3} | {status:<11} | {title:<19} | {description}")
            print(f"\nTotal: {len(tasks)} tasks")

    # === User Story 3: Update Task ===

    def _handle_update_task(self) -> None:
        """Handle updating an existing task."""
        print("\n--- Update Task ---")
        task_id = self._get_task_id()
        if task_id is None:
            return
        new_title = input("Enter new title (leave blank to keep current): ")
        new_desc = input("Enter new description (leave blank to keep current): ")
        try:
            self.repository.update_task(
                task_id,
                title=new_title if new_title.strip() else None,
                description=new_desc if new_desc else None
            )
            print(f"Task {task_id} updated successfully!")
        except TaskNotFoundError:
            print(f"Error: Task {task_id} not found.")
        except InvalidTaskError as e:
            print(f"Error: {e}")

    # === User Story 4: Delete Task ===

    def _handle_delete_task(self) -> None:
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        task_id = self._get_task_id()
        if task_id is None:
            return
        try:
            self.repository.delete_task(task_id)
            print(f"Task {task_id} deleted successfully!")
        except TaskNotFoundError:
            print(f"Error: Task {task_id} not found.")

    # === User Story 5: Mark Complete/Incomplete ===

    def _handle_mark_complete(self) -> None:
        """Handle marking task as complete or incomplete."""
        print("\n--- Mark Complete/Incomplete ---")
        task_id = self._get_task_id()
        if task_id is None:
            return
        while True:
            status_choice = input("Mark as (c)omplete or (i)ncomplete: ").lower()
            if status_choice in ('c', 'complete'):
                completed = True
                status_text = "Complete"
                break
            elif status_choice in ('i', 'incomplete'):
                completed = False
                status_text = "Incomplete"
                break
            print("Error: Please enter 'c' for complete or 'i' for incomplete.")
        try:
            self.repository.toggle_complete(task_id, completed)
            print(f"Task {task_id} marked as {status_text}!")
        except TaskNotFoundError:
            print(f"Error: Task {task_id} not found.")

    # === Shared Helpers ===

    def _get_task_id(self) -> int | None:
        """Get and validate a task ID from user input.

        Returns:
            The task ID if valid, None if invalid.
        """
        try:
            return int(input("Enter task ID: "))
        except ValueError:
            print("Error: Please enter a valid number.")
            return None
