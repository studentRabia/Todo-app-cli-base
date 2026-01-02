"""Main entry point for the Todo Application."""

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


def main() -> None:
    """Run the main application loop."""
    service = TaskService()

    while True:
        display_menu()
        choice = get_user_choice()

        if choice is None:
            print("\nInvalid choice. Please enter 1-6.")
            continue

        if choice == 1:
            handle_add(service)
        elif choice == 2:
            handle_list(service)
        elif choice == 3:
            handle_complete(service)
        elif choice == 4:
            handle_update(service)
        elif choice == 5:
            handle_delete(service)
        elif choice == 6:
            handle_exit()
            break


if __name__ == "__main__":
    main()
