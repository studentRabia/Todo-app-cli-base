"""Task model definition."""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item in the application.

    Attributes:
        id: Unique positive integer identifier (auto-generated, never reused)
        title: The task title (required, non-empty string)
        description: Optional detailed description (defaults to empty string)
        completed: Completion status (defaults to False/incomplete)
    """

    id: int
    title: str
    description: str = ""
    completed: bool = False
