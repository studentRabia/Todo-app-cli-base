# Quickstart Guide: Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Phase**: 1 - Design

## Prerequisites

- **Python**: 3.13 or higher
- **UV**: Package manager (install from https://docs.astral.sh/uv/)
- **Git**: For cloning the repository

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd todo-ph1-hacakathon
```

### 2. Setup Python Environment with UV

```bash
# Create virtual environment and install dependencies
uv sync

# Or if starting fresh
uv venv
uv pip install -e .
```

### 3. Verify Installation

```bash
# Check Python version
uv run python --version
# Should output: Python 3.13.x or higher
```

## Running the Application

### Start the Todo App

```bash
uv run python -m src.main
```

Or using the package entry point (if configured):

```bash
uv run todo
```

### Expected Output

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

## Basic Usage

### Add a Task

1. Enter `1` at the menu
2. Type your task title and press Enter
3. Type a description (optional) and press Enter

**Example**:
```text
Enter choice: 1
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread

Task added successfully!
ID: 1
Title: Buy groceries
Description: Milk, eggs, bread
```

### List All Tasks

1. Enter `2` at the menu

**Example**:
```text
Enter choice: 2

=== Your Tasks ===

[1] [ ] Buy groceries
    Milk, eggs, bread

---
Total: 1 task(s)
Legend: [ ] = incomplete, [x] = complete
```

### Mark Task Complete

1. Enter `3` at the menu
2. Enter the task ID

**Example**:
```text
Enter choice: 3
Enter task ID to toggle: 1

Task #1 marked as complete.
```

### Update a Task

1. Enter `4` at the menu
2. Enter the task ID
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

**Example**:
```text
Enter choice: 4
Enter task ID to update: 1

Current title: Buy groceries
Enter new title (press Enter to keep current): Buy organic groceries

Current description: Milk, eggs, bread
Enter new description (press Enter to keep current):

Task #1 updated successfully!
Title: Buy organic groceries
Description: Milk, eggs, bread
```

### Delete a Task

1. Enter `5` at the menu
2. Enter the task ID

**Example**:
```text
Enter choice: 5
Enter task ID to delete: 1

Task #1 "Buy organic groceries" deleted successfully.
```

### Exit the Application

1. Enter `6` at the menu

**Example**:
```text
Enter choice: 6

Goodbye! Your tasks have been cleared.
```

## Running Tests

### Run All Tests

```bash
uv run pytest
```

### Run with Coverage Report

```bash
uv run pytest --cov=src --cov-report=term-missing
```

### Run Specific Test File

```bash
uv run pytest tests/unit/test_task_service.py
```

## Platform-Specific Notes

### Windows (WSL 2)

For Windows users, we recommend running via WSL 2:

1. **Install WSL 2** (if not already installed):
   ```powershell
   wsl --install
   ```

2. **Open WSL terminal** and navigate to the project:
   ```bash
   cd /mnt/c/path/to/todo-ph1-hacakathon
   ```

3. **Install UV in WSL**:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

4. **Run the application**:
   ```bash
   uv run python -m src.main
   ```

### macOS

No special configuration needed. Install UV via:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Linux

No special configuration needed. Install UV via:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Troubleshooting

### "Command not found: uv"

Ensure UV is installed and in your PATH:
```bash
export PATH="$HOME/.cargo/bin:$PATH"
```

### "Python version not found"

Ensure Python 3.13+ is installed:
```bash
uv python install 3.13
```

### "Module not found: src"

Run from the project root directory and ensure you're using `uv run`:
```bash
cd todo-ph1-hacakathon
uv run python -m src.main
```

## Project Structure

```text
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
├── specs/                    # Specification documents
├── pyproject.toml           # Project configuration
└── README.md                # Main documentation
```

## Demo Workflow

Complete demo showing all features:

```text
# 1. Start application
$ uv run python -m src.main

# 2. Add first task
Enter choice: 1
Enter task title: Complete Phase I
Enter task description: Build console todo app
→ Task added (ID: 1)

# 3. Add second task
Enter choice: 1
Enter task title: Write tests
Enter task description:
→ Task added (ID: 2)

# 4. List tasks
Enter choice: 2
→ Shows both tasks as incomplete

# 5. Mark first task complete
Enter choice: 3
Enter task ID: 1
→ Task #1 marked as complete

# 6. Update second task
Enter choice: 4
Enter task ID: 2
New title: Write unit tests
New description: Cover 80% minimum
→ Task #2 updated

# 7. List tasks again
Enter choice: 2
→ Shows task 1 complete, task 2 incomplete with new title

# 8. Delete a task
Enter choice: 5
Enter task ID: 1
→ Task #1 deleted

# 9. Exit
Enter choice: 6
→ Goodbye message, application exits
```
