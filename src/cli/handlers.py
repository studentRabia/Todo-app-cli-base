"""Command handlers for CLI operations."""

from src.services.task_service import TaskService


def handle_add(service: TaskService) -> None:
    """
    Handle the add task command.

    Prompts user for title and description, creates task.

    Args:
        service: The TaskService instance
    """
    title = input("Enter task title: ").strip()

    if not title:
        print("\nError: Title cannot be empty.")
        return

    description = input("Enter task description (optional, press Enter to skip): ").strip()

    try:
        task = service.add_task(title, description)
        print(f"\nTask added successfully!")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        if task.description:
            print(f"Description: {task.description}")
    except ValueError as e:
        print(f"\nError: {e}")


def handle_list(service: TaskService) -> None:
    """
    Handle the list tasks command.

    Displays all tasks with ID, status indicator, title, and description.

    Args:
        service: The TaskService instance
    """
    tasks = service.list_tasks()

    if not tasks:
        print("\nNo tasks yet. Add one with option 1!")
        return

    print("\n=== Your Tasks ===\n")
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"[{task.id}] {status} {task.title}")
        if task.description:
            print(f"    {task.description}")
        print()

    print("---")
    print(f"Total: {len(tasks)} task(s)")
    print("Legend: [ ] = incomplete, [x] = complete")


def handle_complete(service: TaskService) -> None:
    """
    Handle the mark complete/incomplete command.

    Prompts for task ID and toggles completion status.

    Args:
        service: The TaskService instance
    """
    task_id_str = input("Enter task ID to toggle: ").strip()

    try:
        task_id = int(task_id_str)
    except ValueError:
        print("\nError: Please enter a valid number.")
        return

    try:
        task = service.toggle_complete(task_id)
        status = "complete" if task.completed else "incomplete"
        print(f"\nTask #{task.id} marked as {status}.")
    except KeyError:
        print(f"\nError: Task with ID {task_id} not found.")


def handle_update(service: TaskService) -> None:
    """
    Handle the update task command.

    Prompts for task ID, shows current values, allows updating title and description.

    Args:
        service: The TaskService instance
    """
    task_id_str = input("Enter task ID to update: ").strip()

    try:
        task_id = int(task_id_str)
    except ValueError:
        print("\nError: Please enter a valid number.")
        return

    task = service.get_task(task_id)
    if task is None:
        print(f"\nError: Task with ID {task_id} not found.")
        return

    print(f"\nCurrent title: {task.title}")
    new_title = input("Enter new title (press Enter to keep current): ").strip()

    print(f"\nCurrent description: {task.description or '(none)'}")
    new_description = input("Enter new description (press Enter to keep current): ").strip()

    # Determine what to pass to update_task
    title_to_update = new_title if new_title else None
    description_to_update = new_description if new_description else None

    # Handle edge case: if user entered whitespace that got stripped to empty
    if new_title == "" and task.title:
        title_to_update = None
    if new_description == "" and task.description:
        description_to_update = None

    try:
        updated = service.update_task(task_id, title=title_to_update, description=description_to_update)
        print(f"\nTask #{updated.id} updated successfully!")
        print(f"Title: {updated.title}")
        print(f"Description: {updated.description or '(none)'}")
    except ValueError as e:
        print(f"\nError: {e}")


def handle_delete(service: TaskService) -> None:
    """
    Handle the delete task command.

    Prompts for task ID and deletes the task.

    Args:
        service: The TaskService instance
    """
    task_id_str = input("Enter task ID to delete: ").strip()

    try:
        task_id = int(task_id_str)
    except ValueError:
        print("\nError: Please enter a valid number.")
        return

    try:
        task = service.delete_task(task_id)
        print(f"\nTask #{task.id} \"{task.title}\" deleted successfully.")
    except KeyError:
        print(f"\nError: Task with ID {task_id} not found.")


def handle_exit() -> None:
    """Handle the exit command."""
    print("\nGoodbye! Your tasks have been cleared.")
