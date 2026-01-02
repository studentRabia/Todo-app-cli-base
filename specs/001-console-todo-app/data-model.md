# Data Model: In-Memory Python Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Phase**: 1 - Design

## Entities

### Task

The primary and only entity in Phase I. Represents a single todo item.

#### Definition

```python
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
```

#### Field Specifications

| Field | Type | Required | Default | Constraints |
|-------|------|----------|---------|-------------|
| id | int | Yes | Auto-generated | Positive integer, unique, never reused |
| title | str | Yes | None | Non-empty string |
| description | str | No | "" | Any string (can be empty) |
| completed | bool | No | False | True = complete, False = incomplete |

#### Validation Rules

| Rule ID | Field | Rule | Error Message |
|---------|-------|------|---------------|
| V-001 | title | Must not be empty or whitespace-only | "Title cannot be empty." |
| V-002 | id | Must be positive integer | "Invalid task ID." |
| V-003 | id | Must exist for update/delete/toggle | "Task with ID {id} not found." |

---

## Storage Model

### TaskStore

In-memory storage container for all tasks.

#### Definition

```python
class TaskStore:
    """
    In-memory storage for Task entities.

    Attributes:
        tasks: Dictionary mapping task ID to Task object
        next_id: Counter for generating unique IDs
    """
    tasks: Dict[int, Task]
    next_id: int  # Starts at 1, increments on each add
```

#### Storage Invariants

1. **ID Uniqueness**: Every task has a unique ID
2. **ID Persistence**: IDs are never reused even after deletion
3. **Atomicity**: All operations complete fully or not at all
4. **Consistency**: Storage state is always valid after any operation

#### Operations

| Operation | Input | Output | Side Effects |
|-----------|-------|--------|--------------|
| add | title, description? | Task | Creates task, increments next_id |
| get | id | Task \| None | None |
| list | - | List[Task] | None |
| update | id, title?, description? | Task | Modifies existing task |
| delete | id | bool | Removes task from storage |
| toggle | id | Task | Flips completed status |

---

## State Transitions

### Task Completion Status

```text
                    toggle_complete(id)
    ┌─────────────────────────────────────────┐
    │                                         │
    ▼                                         │
┌───────────┐                          ┌──────┴────┐
│ INCOMPLETE │ ─── toggle_complete ───▶│ COMPLETE  │
│ (default)  │                          │           │
└───────────┘                          └───────────┘
    ▲                                         │
    │                                         │
    └─────────────────────────────────────────┘
                    toggle_complete(id)
```

### Task Lifecycle

```text
┌─────────┐     add_task()      ┌────────────┐
│ (none)  │ ──────────────────▶ │  CREATED   │
└─────────┘                     │ (incomplete)│
                                └──────┬─────┘
                                       │
                    ┌──────────────────┼──────────────────┐
                    │                  │                  │
                    ▼                  ▼                  ▼
            ┌───────────┐      ┌───────────┐      ┌───────────┐
            │  UPDATE   │      │  TOGGLE   │      │  DELETE   │
            │ (title or │      │ (complete │      │ (removed) │
            │  desc)    │      │  status)  │      │           │
            └───────────┘      └───────────┘      └───────────┘
```

---

## Data Examples

### Sample Tasks

```python
# Task 1: Newly created, incomplete
Task(id=1, title="Buy groceries", description="Milk, eggs, bread", completed=False)

# Task 2: Completed task
Task(id=2, title="Call dentist", description="", completed=True)

# Task 3: Title only, no description
Task(id=3, title="Review PR", description="", completed=False)
```

### Sample Storage State

```python
TaskStore(
    tasks={
        1: Task(id=1, title="Buy groceries", description="Milk, eggs, bread", completed=False),
        2: Task(id=2, title="Call dentist", description="", completed=True),
        3: Task(id=3, title="Review PR", description="", completed=False),
    },
    next_id=4  # Next task will get ID 4
)
```

---

## Display Format

### List View

When displaying tasks, use clear visual indicators:

```text
=== Your Tasks ===

[1] [ ] Buy groceries
    Milk, eggs, bread

[2] [x] Call dentist

[3] [ ] Review PR

Legend: [ ] = incomplete, [x] = complete
```

### Detail View (for update confirmation)

```text
Task #1
Title: Buy groceries
Description: Milk, eggs, bread
Status: Incomplete
```

---

## Future Phase Considerations

This data model is designed for extensibility in later phases:

| Phase | Addition | Model Impact |
|-------|----------|--------------|
| II | Web interface | Task model unchanged, add API serialization |
| III | Persistence | Add TaskRepository, Task model unchanged |
| IV | Priority | Add `priority: int` field to Task |
| V | Due dates | Add `due_date: datetime` field to Task |

The core Task dataclass remains stable; storage layer abstracts persistence.
