"""
CLI package - Command-line interface components for the todo application.

Contains menu display and command handler functions.
"""

from .menu import display_menu, get_user_choice
from .handlers import (
    handle_add,
    handle_list,
    handle_complete,
    handle_update,
    handle_delete,
    handle_exit,
)

__all__ = [
    "display_menu",
    "get_user_choice",
    "handle_add",
    "handle_list",
    "handle_complete",
    "handle_update",
    "handle_delete",
    "handle_exit",
]
