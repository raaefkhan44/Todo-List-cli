"""Task entity dataclass."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique positive integer identifier (auto-assigned)
        title: Required non-empty string (max 200 chars)
        description: Optional string (max 1000 chars, defaults to empty)
        completed: Boolean flag for completion status (defaults to False)
    """

    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self) -> None:
        """Validate task attributes after initialization."""
        # Strip whitespace from title
        self.title = self.title.strip()
        # Ensure description is never None
        if self.description is None:
            self.description = ""
        # Strip whitespace from description
        self.description = self.description.strip()
