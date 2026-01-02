"""Task service for managing todo tasks."""

from src.models.task import Task


class TaskService:
    """
    Service class for managing Task entities with in-memory storage.

    Provides CRUD operations and task completion toggling.
    All operations are performed on an in-memory dictionary.
    """

    def __init__(self) -> None:
        """Initialize the task service with empty storage."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Create a new task with the given title and description.

        Args:
            title: The task title (must not be empty or whitespace-only)
            description: Optional task description (defaults to empty string)

        Returns:
            The newly created Task with auto-assigned ID

        Raises:
            ValueError: If title is empty or whitespace-only
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty.")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip() if description else "",
            completed=False,
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def list_tasks(self) -> list[Task]:
        """
        Get all tasks as a list.

        Returns:
            List of all Task objects (may be empty)
        """
        return list(self._tasks.values())

    def get_task(self, task_id: int) -> Task | None:
        """
        Get a task by its ID.

        Args:
            task_id: The unique task identifier

        Returns:
            The Task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def toggle_complete(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The unique task identifier

        Returns:
            The updated Task with flipped completion status

        Raises:
            KeyError: If task with given ID does not exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found.")

        task = self._tasks[task_id]
        task.completed = not task.completed
        return task

    def update_task(
        self, task_id: int, title: str | None = None, description: str | None = None
    ) -> Task:
        """
        Update an existing task's title and/or description.

        Args:
            task_id: The unique task identifier
            title: New title (None to keep current value)
            description: New description (None to keep current value)

        Returns:
            The updated Task

        Raises:
            KeyError: If task with given ID does not exist
            ValueError: If new title is empty or whitespace-only
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found.")

        task = self._tasks[task_id]

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty.")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return task

    def delete_task(self, task_id: int) -> Task:
        """
        Delete a task by its ID.

        Args:
            task_id: The unique task identifier

        Returns:
            The deleted Task

        Raises:
            KeyError: If task with given ID does not exist
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found.")

        return self._tasks.pop(task_id)
