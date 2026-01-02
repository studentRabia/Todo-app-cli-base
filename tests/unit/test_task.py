"""Unit tests for the Task dataclass."""

from src.models.task import Task


class TestTask:
    """Tests for Task dataclass."""

    def test_task_creation_with_all_fields(self) -> None:
        """Test creating a task with all fields specified."""
        task = Task(id=1, title="Test task", description="A description", completed=True)

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "A description"
        assert task.completed is True

    def test_task_creation_with_defaults(self) -> None:
        """Test creating a task with default values."""
        task = Task(id=1, title="Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == ""
        assert task.completed is False

    def test_task_id_is_int(self) -> None:
        """Test that task ID is an integer."""
        task = Task(id=42, title="Test")
        assert isinstance(task.id, int)

    def test_task_title_is_str(self) -> None:
        """Test that task title is a string."""
        task = Task(id=1, title="My title")
        assert isinstance(task.title, str)

    def test_task_description_is_str(self) -> None:
        """Test that task description is a string."""
        task = Task(id=1, title="Test", description="Some description")
        assert isinstance(task.description, str)

    def test_task_completed_is_bool(self) -> None:
        """Test that task completed is a boolean."""
        task = Task(id=1, title="Test")
        assert isinstance(task.completed, bool)

    def test_task_equality(self) -> None:
        """Test that tasks with same values are equal."""
        task1 = Task(id=1, title="Test", description="Desc", completed=False)
        task2 = Task(id=1, title="Test", description="Desc", completed=False)
        assert task1 == task2

    def test_task_inequality(self) -> None:
        """Test that tasks with different values are not equal."""
        task1 = Task(id=1, title="Test")
        task2 = Task(id=2, title="Test")
        assert task1 != task2
