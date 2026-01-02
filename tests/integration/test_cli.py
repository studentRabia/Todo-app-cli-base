"""Integration tests for CLI functionality."""

from io import StringIO
from unittest.mock import patch

from src.cli.menu import display_menu, get_user_choice
from src.cli.handlers import (
    handle_add,
    handle_list,
    handle_complete,
    handle_update,
    handle_delete,
    handle_exit,
)
from src.services.task_service import TaskService


class TestMenuDisplay:
    """Tests for menu display functionality."""

    def test_display_menu_shows_all_options(self) -> None:
        """Test that menu displays all 6 options."""
        with patch("sys.stdout", new=StringIO()) as output:
            display_menu()
            menu_output = output.getvalue()

        assert "1. Add task" in menu_output
        assert "2. List tasks" in menu_output
        assert "3. Mark complete/incomplete" in menu_output
        assert "4. Update task" in menu_output
        assert "5. Delete task" in menu_output
        assert "6. Exit" in menu_output

    def test_display_menu_shows_title(self) -> None:
        """Test that menu displays application title."""
        with patch("sys.stdout", new=StringIO()) as output:
            display_menu()
            menu_output = output.getvalue()

        assert "Todo Application" in menu_output


class TestMenuInput:
    """Tests for menu input handling."""

    def test_get_user_choice_valid_input(self) -> None:
        """Test valid menu choices return correct integer."""
        for i in range(1, 7):
            with patch("builtins.input", return_value=str(i)):
                assert get_user_choice() == i

    def test_get_user_choice_invalid_number(self) -> None:
        """Test invalid numbers return None."""
        with patch("builtins.input", return_value="7"):
            assert get_user_choice() is None

        with patch("builtins.input", return_value="0"):
            assert get_user_choice() is None

    def test_get_user_choice_non_numeric(self) -> None:
        """Test non-numeric input returns None."""
        with patch("builtins.input", return_value="abc"):
            assert get_user_choice() is None

    def test_get_user_choice_empty_input(self) -> None:
        """Test empty input returns None."""
        with patch("builtins.input", return_value=""):
            assert get_user_choice() is None


class TestHandlerIntegration:
    """Integration tests for command handlers."""

    def test_add_and_list_workflow(self) -> None:
        """Test adding a task and then listing it."""
        service = TaskService()

        # Add a task
        with patch("builtins.input", side_effect=["Test task", "Description"]):
            with patch("sys.stdout", new=StringIO()):
                handle_add(service)

        # Verify it's in the list
        tasks = service.list_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Test task"
        assert tasks[0].description == "Description"

    def test_add_complete_list_workflow(self) -> None:
        """Test adding, completing, and listing a task."""
        service = TaskService()

        # Add a task
        with patch("builtins.input", side_effect=["Test task", ""]):
            with patch("sys.stdout", new=StringIO()):
                handle_add(service)

        # Complete the task
        with patch("builtins.input", return_value="1"):
            with patch("sys.stdout", new=StringIO()):
                handle_complete(service)

        # Verify it's completed
        task = service.get_task(1)
        assert task is not None
        assert task.completed is True

    def test_add_update_workflow(self) -> None:
        """Test adding and updating a task."""
        service = TaskService()

        # Add a task
        with patch("builtins.input", side_effect=["Original", "Desc"]):
            with patch("sys.stdout", new=StringIO()):
                handle_add(service)

        # Update the task
        with patch("builtins.input", side_effect=["1", "Updated", "New desc"]):
            with patch("sys.stdout", new=StringIO()):
                handle_update(service)

        # Verify update
        task = service.get_task(1)
        assert task is not None
        assert task.title == "Updated"
        assert task.description == "New desc"

    def test_add_delete_workflow(self) -> None:
        """Test adding and deleting a task."""
        service = TaskService()

        # Add a task
        with patch("builtins.input", side_effect=["Test task", ""]):
            with patch("sys.stdout", new=StringIO()):
                handle_add(service)

        assert len(service.list_tasks()) == 1

        # Delete the task
        with patch("builtins.input", return_value="1"):
            with patch("sys.stdout", new=StringIO()):
                handle_delete(service)

        assert len(service.list_tasks()) == 0

    def test_list_empty_message(self) -> None:
        """Test list shows appropriate message when empty."""
        service = TaskService()

        with patch("sys.stdout", new=StringIO()) as output:
            handle_list(service)

        assert "No tasks yet" in output.getvalue()

    def test_exit_shows_farewell(self) -> None:
        """Test exit shows farewell message."""
        with patch("sys.stdout", new=StringIO()) as output:
            handle_exit()

        assert "Goodbye" in output.getvalue()


class TestErrorHandling:
    """Tests for error handling in CLI."""

    def test_add_empty_title_shows_error(self) -> None:
        """Test adding task with empty title shows error."""
        service = TaskService()

        with patch("builtins.input", side_effect=["", ""]):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_add(service)

        assert "Error" in output.getvalue()
        assert len(service.list_tasks()) == 0

    def test_complete_invalid_id_shows_error(self) -> None:
        """Test completing non-existent task shows error."""
        service = TaskService()

        with patch("builtins.input", return_value="999"):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_complete(service)

        assert "not found" in output.getvalue()

    def test_complete_non_numeric_shows_error(self) -> None:
        """Test completing with non-numeric input shows error."""
        service = TaskService()

        with patch("builtins.input", return_value="abc"):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_complete(service)

        assert "valid number" in output.getvalue()

    def test_update_invalid_id_shows_error(self) -> None:
        """Test updating non-existent task shows error."""
        service = TaskService()

        with patch("builtins.input", return_value="999"):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_update(service)

        assert "not found" in output.getvalue()

    def test_delete_invalid_id_shows_error(self) -> None:
        """Test deleting non-existent task shows error."""
        service = TaskService()

        with patch("builtins.input", return_value="999"):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_delete(service)

        assert "not found" in output.getvalue()

    def test_delete_non_numeric_shows_error(self) -> None:
        """Test deleting with non-numeric input shows error."""
        service = TaskService()

        with patch("builtins.input", return_value="abc"):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_delete(service)

        assert "valid number" in output.getvalue()

    def test_update_non_numeric_shows_error(self) -> None:
        """Test updating with non-numeric input shows error."""
        service = TaskService()

        with patch("builtins.input", return_value="abc"):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_update(service)

        assert "valid number" in output.getvalue()


class TestHandlerOutputs:
    """Tests for handler output messages."""

    def test_add_shows_success_message(self) -> None:
        """Test add handler shows success message with task details."""
        service = TaskService()

        with patch("builtins.input", side_effect=["My Task", "My Description"]):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_add(service)

        output_text = output.getvalue()
        assert "Task added successfully" in output_text
        assert "ID: 1" in output_text
        assert "Title: My Task" in output_text
        assert "Description: My Description" in output_text

    def test_add_without_description_shows_success(self) -> None:
        """Test add handler shows success without description field."""
        service = TaskService()

        with patch("builtins.input", side_effect=["My Task", ""]):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_add(service)

        output_text = output.getvalue()
        assert "Task added successfully" in output_text
        assert "ID: 1" in output_text

    def test_list_shows_task_details(self) -> None:
        """Test list handler shows task details properly."""
        service = TaskService()
        service.add_task("Task 1", "Description 1")
        service.add_task("Task 2", "")

        with patch("sys.stdout", new=StringIO()) as output:
            handle_list(service)

        output_text = output.getvalue()
        assert "Your Tasks" in output_text
        assert "[1] [ ] Task 1" in output_text
        assert "Description 1" in output_text
        assert "[2] [ ] Task 2" in output_text
        assert "Total: 2 task(s)" in output_text
        assert "Legend:" in output_text

    def test_list_shows_completed_status(self) -> None:
        """Test list shows completed status correctly."""
        service = TaskService()
        task = service.add_task("Completed Task")
        service.toggle_complete(task.id)

        with patch("sys.stdout", new=StringIO()) as output:
            handle_list(service)

        assert "[1] [x] Completed Task" in output.getvalue()

    def test_complete_shows_status_message(self) -> None:
        """Test complete handler shows status change message."""
        service = TaskService()
        service.add_task("Test Task")

        with patch("builtins.input", return_value="1"):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_complete(service)

        assert "Task #1 marked as complete" in output.getvalue()

    def test_complete_toggle_back_shows_incomplete(self) -> None:
        """Test toggling back shows incomplete status."""
        service = TaskService()
        task = service.add_task("Test Task")
        service.toggle_complete(task.id)

        with patch("builtins.input", return_value="1"):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_complete(service)

        assert "Task #1 marked as incomplete" in output.getvalue()

    def test_update_shows_success_message(self) -> None:
        """Test update handler shows success with updated details."""
        service = TaskService()
        service.add_task("Original", "Old Desc")

        with patch("builtins.input", side_effect=["1", "Updated", "New Desc"]):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_update(service)

        output_text = output.getvalue()
        assert "Task #1 updated successfully" in output_text
        assert "Title: Updated" in output_text
        assert "Description: New Desc" in output_text

    def test_update_keep_current_values(self) -> None:
        """Test update with empty input keeps current values."""
        service = TaskService()
        service.add_task("Original", "Original Desc")

        with patch("builtins.input", side_effect=["1", "", ""]):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_update(service)

        output_text = output.getvalue()
        assert "Task #1 updated successfully" in output_text
        task = service.get_task(1)
        assert task is not None
        assert task.title == "Original"
        assert task.description == "Original Desc"

    def test_delete_shows_success_message(self) -> None:
        """Test delete handler shows success with task title."""
        service = TaskService()
        service.add_task("Task To Delete")

        with patch("builtins.input", return_value="1"):
            with patch("sys.stdout", new=StringIO()) as output:
                handle_delete(service)

        output_text = output.getvalue()
        assert 'Task #1 "Task To Delete" deleted successfully' in output_text


class TestMainLoop:
    """Tests for main application loop."""

    def test_main_exits_on_choice_6(self) -> None:
        """Test main loop exits when user selects 6."""
        from src.main import main

        with patch("builtins.input", return_value="6"):
            with patch("sys.stdout", new=StringIO()) as output:
                main()

        assert "Goodbye" in output.getvalue()

    def test_main_shows_invalid_choice_message(self) -> None:
        """Test main loop shows invalid choice and continues."""
        from src.main import main

        # First invalid choice, then exit
        with patch("builtins.input", side_effect=["7", "6"]):
            with patch("sys.stdout", new=StringIO()) as output:
                main()

        output_text = output.getvalue()
        assert "Invalid choice. Please enter 1-6." in output_text
        assert "Goodbye" in output_text

    def test_main_handles_all_menu_options(self) -> None:
        """Test main loop can handle all menu options."""
        from src.main import main

        # Add task, list, complete, update, delete, exit
        inputs = [
            "1", "Test Task", "Description",  # Add
            "2",  # List
            "3", "1",  # Complete
            "4", "1", "", "",  # Update (keep current)
            "5", "1",  # Delete
            "6",  # Exit
        ]

        with patch("builtins.input", side_effect=inputs):
            with patch("sys.stdout", new=StringIO()) as output:
                main()

        output_text = output.getvalue()
        assert "Task added successfully" in output_text
        assert "Your Tasks" in output_text
        assert "marked as complete" in output_text
        assert "updated successfully" in output_text
        assert "deleted successfully" in output_text
        assert "Goodbye" in output_text
