# Todo Application - Phase I

A simple in-memory Python console todo application implementing core CRUD operations.

## Features

- Add tasks with title and optional description
- List all tasks with status indicators
- Mark tasks complete/incomplete
- Update task title and description
- Delete tasks
- Menu-driven navigation

## Requirements

- Python 3.13+
- UV package manager

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd todo-ph1-hacakathon

# Install dependencies
uv sync
```

## Usage

```bash
# Run the application
uv run python -m src.main
```

### Menu Options

1. **Add task** - Create a new task with title and description
2. **List tasks** - View all tasks with completion status
3. **Mark complete/incomplete** - Toggle task completion
4. **Update task** - Modify task title or description
5. **Delete task** - Remove a task by ID
6. **Exit** - Close the application

## Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src --cov-report=term-missing
```

## Project Structure

```
todo-ph1-hacakathon/
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point
│   ├── models/
│   │   └── task.py          # Task dataclass
│   ├── services/
│   │   └── task_service.py  # Business logic
│   └── cli/
│       ├── menu.py          # Menu display
│       └── handlers.py      # Command handlers
├── tests/
│   ├── unit/
│   └── integration/
└── pyproject.toml
```

## Development

This is Phase I of a multi-phase todo application project, focusing on:
- In-memory storage (no persistence)
- Console-only interface
- Single-user operation
