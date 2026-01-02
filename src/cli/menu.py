"""Menu display and navigation functions."""


def display_menu() -> None:
    """Display the main application menu."""
    print("\n=== Todo Application ===\n")
    print("1. Add task")
    print("2. List tasks")
    print("3. Mark complete/incomplete")
    print("4. Update task")
    print("5. Delete task")
    print("6. Exit")
    print()


def get_user_choice() -> int | None:
    """
    Get and validate user menu choice.

    Returns:
        Integer choice (1-6) if valid, None if invalid
    """
    try:
        choice = input("Enter choice: ").strip()
        if not choice:
            return None
        choice_int = int(choice)
        if 1 <= choice_int <= 6:
            return choice_int
        return None
    except ValueError:
        return None
