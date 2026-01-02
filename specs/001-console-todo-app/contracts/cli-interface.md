# CLI Interface Contract: Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Phase**: 1 - Design

## Overview

This document defines the command-line interface contract for the Phase I console todo application. Since this is a console application (not a web API), contracts are defined as CLI input/output specifications.

---

## Menu Interface

### Main Menu Display

**Trigger**: Application start or after any operation completes

**Output Format**:
```text
=== Todo Application ===

1. Add task
2. List tasks
3. Mark complete/incomplete
4. Update task
5. Delete task
6. Exit

Enter choice:
```

**Input**: Single digit 1-6 or corresponding word

**Validation**:
- Accept: "1", "2", "3", "4", "5", "6"
- Reject: Any other input with message "Invalid choice. Please enter 1-6."

---

## Command Contracts

### 1. Add Task

**Menu Option**: 1

**Input Flow**:
```text
Enter task title: <user input>
Enter task description (optional, press Enter to skip): <user input>
```

**Success Output**:
```text
Task added successfully!
ID: {id}
Title: {title}
Description: {description or "(none)"}
```

**Error Cases**:
| Condition | Output |
|-----------|--------|
| Empty title | "Error: Title cannot be empty." |
| Whitespace-only title | "Error: Title cannot be empty." |

---

### 2. List Tasks

**Menu Option**: 2

**Input**: None required

**Output (tasks exist)**:
```text
=== Your Tasks ===

[{id}] [{status}] {title}
    {description}

[{id}] [{status}] {title}
    {description}

---
Total: {count} task(s)
Legend: [ ] = incomplete, [x] = complete
```

**Output (no tasks)**:
```text
=== Your Tasks ===

No tasks yet. Add one with option 1!
```

**Status Indicators**:
- `[ ]` = incomplete
- `[x]` = complete

---

### 3. Mark Complete/Incomplete

**Menu Option**: 3

**Input Flow**:
```text
Enter task ID to toggle: <user input>
```

**Success Output**:
```text
Task #{id} marked as {complete|incomplete}.
```

**Error Cases**:
| Condition | Output |
|-----------|--------|
| Invalid ID format | "Error: Please enter a valid number." |
| ID not found | "Error: Task with ID {id} not found." |
| Negative ID | "Error: Please enter a valid number." |

---

### 4. Update Task

**Menu Option**: 4

**Input Flow**:
```text
Enter task ID to update: <user input>

Current title: {current_title}
Enter new title (press Enter to keep current): <user input>

Current description: {current_description or "(none)"}
Enter new description (press Enter to keep current): <user input>
```

**Success Output**:
```text
Task #{id} updated successfully!
Title: {new_title}
Description: {new_description or "(none)"}
```

**Error Cases**:
| Condition | Output |
|-----------|--------|
| Invalid ID format | "Error: Please enter a valid number." |
| ID not found | "Error: Task with ID {id} not found." |
| New title is empty/whitespace | "Error: Title cannot be empty." |

**Behavior Notes**:
- Pressing Enter without input preserves current value
- Both title and description can be updated in one operation
- Updating to empty description is allowed (clears description)

---

### 5. Delete Task

**Menu Option**: 5

**Input Flow**:
```text
Enter task ID to delete: <user input>
```

**Success Output**:
```text
Task #{id} "{title}" deleted successfully.
```

**Error Cases**:
| Condition | Output |
|-----------|--------|
| Invalid ID format | "Error: Please enter a valid number." |
| ID not found | "Error: Task with ID {id} not found." |

---

### 6. Exit

**Menu Option**: 6

**Input**: None required

**Output**:
```text
Goodbye! Your tasks have been cleared.
```

**Behavior**: Application terminates with exit code 0

---

## Service Layer Interface

### TaskService Methods

```python
class TaskService:
    """Business logic layer for task operations."""

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Create a new task.

        Args:
            title: Task title (required, non-empty)
            description: Task description (optional)

        Returns:
            The created Task object

        Raises:
            ValueError: If title is empty or whitespace
        """

    def list_tasks(self) -> list[Task]:
        """
        Get all tasks.

        Returns:
            List of all Task objects (may be empty)
        """

    def get_task(self, task_id: int) -> Task | None:
        """
        Get a task by ID.

        Args:
            task_id: The task ID to look up

        Returns:
            Task object if found, None otherwise
        """

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None
    ) -> Task:
        """
        Update a task's title and/or description.

        Args:
            task_id: The task ID to update
            title: New title (None = keep current)
            description: New description (None = keep current)

        Returns:
            The updated Task object

        Raises:
            KeyError: If task_id not found
            ValueError: If new title is empty/whitespace
        """

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: The task ID to delete

        Returns:
            True if deleted successfully

        Raises:
            KeyError: If task_id not found
        """

    def toggle_complete(self, task_id: int) -> Task:
        """
        Toggle a task's completion status.

        Args:
            task_id: The task ID to toggle

        Returns:
            The updated Task object

        Raises:
            KeyError: If task_id not found
        """
```

---

## Error Message Standards

All error messages follow this pattern:
- Prefix: "Error: "
- Clear description of what went wrong
- No stack traces or technical details
- Actionable guidance where appropriate

**Examples**:
```text
Error: Title cannot be empty.
Error: Please enter a valid number.
Error: Task with ID 42 not found.
Error: Invalid choice. Please enter 1-6.
```

---

## Input Handling Standards

### Whitespace Handling
- Strip leading/trailing whitespace from all inputs
- Empty after strip = empty input

### Numeric Input
- Parse as integer
- Reject non-numeric, negative, or zero values
- Reject floating-point inputs

### Text Input
- Accept any non-empty string for title
- Accept any string (including empty) for description
- No maximum length enforcement in Phase I
