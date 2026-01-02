"""Unit tests for the TaskService class."""

import pytest

from src.models.task import Task
from src.services.task_service import TaskService


class TestTaskServiceFixtures:
    """Test fixtures and basic setup for TaskService."""

    def test_task_service_init(self) -> None:
        """Test TaskService initializes with empty storage."""
        service = TaskService()
        assert service.list_tasks() == []

    def test_task_service_has_next_id(self) -> None:
        """Test TaskService starts with next_id of 1."""
        service = TaskService()
        task = service.add_task("Test")
        assert task.id == 1


class TestTaskServiceAddTask:
    """Tests for TaskService.add_task() method."""

    def test_add_task_returns_task(self) -> None:
        """Test add_task returns a Task object."""
        service = TaskService()
        task = service.add_task("Test task")
        assert isinstance(task, Task)

    def test_add_task_with_title_only(self) -> None:
        """Test adding a task with just a title."""
        service = TaskService()
        task = service.add_task("My task")

        assert task.title == "My task"
        assert task.description == ""
        assert task.completed is False

    def test_add_task_with_title_and_description(self) -> None:
        """Test adding a task with title and description."""
        service = TaskService()
        task = service.add_task("My task", "Task description")

        assert task.title == "My task"
        assert task.description == "Task description"

    def test_add_task_assigns_unique_ids(self) -> None:
        """Test that each task gets a unique auto-incremented ID."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_stores_in_service(self) -> None:
        """Test that added task is stored in the service."""
        service = TaskService()
        task = service.add_task("Test task")

        tasks = service.list_tasks()
        assert len(tasks) == 1
        assert tasks[0] == task

    def test_add_task_empty_title_raises_error(self) -> None:
        """Test that empty title raises ValueError."""
        service = TaskService()

        with pytest.raises(ValueError, match="Title cannot be empty"):
            service.add_task("")

    def test_add_task_whitespace_title_raises_error(self) -> None:
        """Test that whitespace-only title raises ValueError."""
        service = TaskService()

        with pytest.raises(ValueError, match="Title cannot be empty"):
            service.add_task("   ")

    def test_add_task_strips_whitespace_from_title(self) -> None:
        """Test that leading/trailing whitespace is stripped from title."""
        service = TaskService()
        task = service.add_task("  My task  ")
        assert task.title == "My task"

    def test_add_task_strips_whitespace_from_description(self) -> None:
        """Test that leading/trailing whitespace is stripped from description."""
        service = TaskService()
        task = service.add_task("Task", "  Description  ")
        assert task.description == "Description"


class TestTaskServiceListTasks:
    """Tests for TaskService.list_tasks() method."""

    def test_list_tasks_empty(self) -> None:
        """Test list_tasks returns empty list when no tasks."""
        service = TaskService()
        assert service.list_tasks() == []

    def test_list_tasks_returns_all_tasks(self) -> None:
        """Test list_tasks returns all added tasks."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        tasks = service.list_tasks()
        assert len(tasks) == 3

    def test_list_tasks_returns_list(self) -> None:
        """Test list_tasks returns a list type."""
        service = TaskService()
        service.add_task("Task")
        result = service.list_tasks()
        assert isinstance(result, list)


class TestTaskServiceGetTask:
    """Tests for TaskService.get_task() method."""

    def test_get_task_returns_task(self) -> None:
        """Test get_task returns the correct task."""
        service = TaskService()
        added_task = service.add_task("Test task")

        retrieved_task = service.get_task(added_task.id)
        assert retrieved_task == added_task

    def test_get_task_not_found_returns_none(self) -> None:
        """Test get_task returns None for non-existent ID."""
        service = TaskService()
        assert service.get_task(999) is None


class TestTaskServiceToggleComplete:
    """Tests for TaskService.toggle_complete() method."""

    def test_toggle_complete_false_to_true(self) -> None:
        """Test toggling incomplete task to complete."""
        service = TaskService()
        task = service.add_task("Test")
        assert task.completed is False

        updated = service.toggle_complete(task.id)
        assert updated.completed is True

    def test_toggle_complete_true_to_false(self) -> None:
        """Test toggling complete task back to incomplete."""
        service = TaskService()
        task = service.add_task("Test")
        service.toggle_complete(task.id)  # Now True
        updated = service.toggle_complete(task.id)  # Now False

        assert updated.completed is False

    def test_toggle_complete_not_found_raises_error(self) -> None:
        """Test toggling non-existent task raises KeyError."""
        service = TaskService()

        with pytest.raises(KeyError, match="Task with ID 999 not found"):
            service.toggle_complete(999)

    def test_toggle_complete_returns_same_task(self) -> None:
        """Test toggle returns the same task object."""
        service = TaskService()
        task = service.add_task("Test")
        updated = service.toggle_complete(task.id)

        assert task is updated


class TestTaskServiceUpdateTask:
    """Tests for TaskService.update_task() method."""

    def test_update_task_title(self) -> None:
        """Test updating task title."""
        service = TaskService()
        task = service.add_task("Original", "Desc")

        updated = service.update_task(task.id, title="Updated")
        assert updated.title == "Updated"
        assert updated.description == "Desc"

    def test_update_task_description(self) -> None:
        """Test updating task description."""
        service = TaskService()
        task = service.add_task("Title", "Original")

        updated = service.update_task(task.id, description="Updated")
        assert updated.title == "Title"
        assert updated.description == "Updated"

    def test_update_task_both_fields(self) -> None:
        """Test updating both title and description."""
        service = TaskService()
        task = service.add_task("Old Title", "Old Desc")

        updated = service.update_task(task.id, title="New Title", description="New Desc")
        assert updated.title == "New Title"
        assert updated.description == "New Desc"

    def test_update_task_none_preserves_value(self) -> None:
        """Test that None values preserve current values."""
        service = TaskService()
        task = service.add_task("Title", "Description")

        updated = service.update_task(task.id, title=None, description=None)
        assert updated.title == "Title"
        assert updated.description == "Description"

    def test_update_task_not_found_raises_error(self) -> None:
        """Test updating non-existent task raises KeyError."""
        service = TaskService()

        with pytest.raises(KeyError, match="Task with ID 999 not found"):
            service.update_task(999, title="New")

    def test_update_task_empty_title_raises_error(self) -> None:
        """Test updating with empty title raises ValueError."""
        service = TaskService()
        task = service.add_task("Original")

        with pytest.raises(ValueError, match="Title cannot be empty"):
            service.update_task(task.id, title="")

    def test_update_task_whitespace_title_raises_error(self) -> None:
        """Test updating with whitespace-only title raises ValueError."""
        service = TaskService()
        task = service.add_task("Original")

        with pytest.raises(ValueError, match="Title cannot be empty"):
            service.update_task(task.id, title="   ")


class TestTaskServiceDeleteTask:
    """Tests for TaskService.delete_task() method."""

    def test_delete_task_removes_from_storage(self) -> None:
        """Test delete removes task from storage."""
        service = TaskService()
        task = service.add_task("Test")

        service.delete_task(task.id)
        assert service.get_task(task.id) is None

    def test_delete_task_returns_deleted_task(self) -> None:
        """Test delete returns the deleted task."""
        service = TaskService()
        task = service.add_task("Test")

        deleted = service.delete_task(task.id)
        assert deleted == task

    def test_delete_task_not_found_raises_error(self) -> None:
        """Test deleting non-existent task raises KeyError."""
        service = TaskService()

        with pytest.raises(KeyError, match="Task with ID 999 not found"):
            service.delete_task(999)

    def test_delete_task_reduces_count(self) -> None:
        """Test delete reduces task count."""
        service = TaskService()
        service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        service.add_task("Task 3")

        assert len(service.list_tasks()) == 3
        service.delete_task(task2.id)
        assert len(service.list_tasks()) == 2
