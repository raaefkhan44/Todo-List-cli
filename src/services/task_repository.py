"""In-memory task repository for managing todo tasks."""

from typing import Optional

from src.models.task import Task


class TaskNotFoundError(Exception):
    """Raised when a task ID is not found in the repository."""

    def __init__(self, task_id: int) -> None:
        self.task_id = task_id
        super().__init__(f"Task {task_id} not found")


class InvalidTaskError(Exception):
    """Raised when task data is invalid."""

    pass


class TaskRepository:
    """In-memory storage for tasks using a Python list.

    Auto-increments task IDs starting from 1.
    IDs are never reused after task deletion.
    """

    def __init__(self) -> None:
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Create a new task with auto-assigned ID.

        Args:
            title: Required task title (non-empty, max 200 chars)
            description: Optional task description (max 1000 chars)

        Returns:
            The created Task object

        Raises:
            InvalidTaskError: If title is empty or too long
        """
        # Validate title
        if not title or not title.strip():
            raise InvalidTaskError("Task title cannot be empty")

        if len(title.strip()) > 200:
            raise InvalidTaskError("Title must be 200 characters or less")

        # Validate description length
        if len(description) > 1000:
            raise InvalidTaskError("Description must be 1000 characters or less")

        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all(self) -> list[Task]:
        """Return all tasks in insertion order.

        Returns:
            List of all tasks
        """
        return self._tasks.copy()

    def get_by_id(self, task_id: int) -> Task:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique task identifier

        Returns:
            The Task object

        Raises:
            TaskNotFoundError: If task_id doesn't exist
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise TaskNotFoundError(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None) -> Task:
        """Update a task's title and/or description.

        Args:
            task_id: The unique task identifier
            title: New title (optional, keeps current if None)
            description: New description (optional, keeps current if None)

        Returns:
            The updated Task object

        Raises:
            TaskNotFoundError: If task_id doesn't exist
            InvalidTaskError: If new title is invalid
        """
        task = self.get_by_id(task_id)

        if title is not None:
            if not title.strip():
                raise InvalidTaskError("Task title cannot be empty")
            if len(title.strip()) > 200:
                raise InvalidTaskError("Title must be 200 characters or less")
            task.title = title

        if description is not None:
            if len(description) > 1000:
                raise InvalidTaskError("Description must be 1000 characters or less")
            task.description = description

        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task by its ID.

        Args:
            task_id: The unique task identifier

        Raises:
            TaskNotFoundError: If task_id doesn't exist
        """
        task = self.get_by_id(task_id)
        self._tasks.remove(task)

    def toggle_complete(self, task_id: int, completed: bool) -> Task:
        """Toggle a task's completion status.

        Args:
            task_id: The unique task identifier
            completed: New completion status

        Returns:
            The updated Task object

        Raises:
            TaskNotFoundError: If task_id doesn't exist
        """
        task = self.get_by_id(task_id)
        task.completed = completed
        return task

    def count(self) -> int:
        """Return the number of tasks in the repository.

        Returns:
            Task count
        """
        return len(self._tasks)
