# Implementation Plan: In-Memory Python Console Todo Application

**Branch**: `001-console-todo-app` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build a fully functional command-line todo application with in-memory storage implementing core CRUD operations (add, list, update, delete, mark complete/incomplete) through a strict spec-driven workflow. The application uses a REPL-style interface with numbered menu options, stores tasks in memory using Python dataclasses, and follows modular architecture to enable future phase progression.

## Technical Context

**Language/Version**: Python 3.13+ (via UV package manager)
**Primary Dependencies**: Python standard library only (dataclasses, typing)
**Storage**: In-memory dictionary (no persistence)
**Testing**: pytest with minimum 80% code coverage
**Target Platform**: Linux, macOS, Windows (via WSL 2)
**Project Type**: Single project (console application)
**Performance Goals**: All in-memory operations <1ms
**Constraints**: No external databases, no file persistence, ~500 lines max
**Scale/Scope**: Single user, session-scoped data, up to 100 tasks

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status | Evidence |
|-----------|-------------|--------|----------|
| I. Functionality-First | Deliver working features before optimization | PASS | Plan prioritizes CRUD operations in P1/P2 order |
| II. Modularity | Separate business logic from I/O | PASS | Architecture separates models, services, CLI layers |
| III. Reliability | Atomic operations, consistent state | PASS | Single-threaded design ensures atomicity |
| IV. Simplicity | Minimal interface, <1ms operations | PASS | Menu-driven UI, in-memory dict storage |
| V. Code Quality | PEP8 compliance | PASS | Using Python with standard linting |
| VI. Test-First | 80% coverage minimum | PASS | pytest configured with coverage target |
| VII. Documentation | README with setup instructions | PASS | Documentation phase included in plan |
| VIII. Technology Adherence | Python 3.x, Claude Code, Spec-Kit Plus only | PASS | No external libraries beyond stdlib |

**Gate Result**: PASSED - All constitution principles satisfied.

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (CLI interface contracts)
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package initialization
├── main.py              # Application entry point, main loop
├── models/
│   ├── __init__.py
│   └── task.py          # Task dataclass definition
├── services/
│   ├── __init__.py
│   └── task_service.py  # Business logic (CRUD operations)
└── cli/
    ├── __init__.py
    ├── menu.py          # Menu display and navigation
    └── handlers.py      # Command handlers (add, list, etc.)

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task.py     # Task model tests
│   └── test_task_service.py  # Service layer tests
└── integration/
    ├── __init__.py
    └── test_cli.py      # End-to-end CLI tests
```

**Structure Decision**: Single project structure selected. Console-only application with clear separation between models (data), services (business logic), and CLI (user interface). This modular approach supports Constitution Principle II (Modularity) and enables future migration to web interfaces in Phase II+.

## Architecture Overview

### Component Diagram

```text
┌─────────────────────────────────────────────────────┐
│                    main.py                          │
│              (Application Entry Point)              │
│                   Main Loop                         │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│                   cli/menu.py                       │
│              (Menu Display & Input)                 │
│  - display_menu()                                   │
│  - get_user_choice()                               │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│                cli/handlers.py                      │
│              (Command Handlers)                     │
│  - handle_add()                                     │
│  - handle_list()                                    │
│  - handle_update()                                  │
│  - handle_delete()                                  │
│  - handle_complete()                                │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│             services/task_service.py                │
│              (Business Logic Layer)                 │
│  - add_task(title, description) -> Task             │
│  - list_tasks() -> List[Task]                       │
│  - update_task(id, title?, desc?) -> Task           │
│  - delete_task(id) -> bool                          │
│  - toggle_complete(id) -> Task                      │
│  - get_task(id) -> Task | None                      │
└─────────────────────┬───────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│               models/task.py                        │
│              (Data Model Layer)                     │
│  @dataclass Task:                                   │
│    - id: int                                        │
│    - title: str                                     │
│    - description: str                               │
│    - completed: bool                                │
└─────────────────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────┐
│              In-Memory Storage                      │
│           Dict[int, Task] + next_id                 │
└─────────────────────────────────────────────────────┘
```

### Data Flow

1. **User Input** → `main.py` main loop
2. **Menu Display** → `cli/menu.py` shows options
3. **Choice Routing** → `cli/handlers.py` processes command
4. **Business Logic** → `services/task_service.py` executes operation
5. **Data Mutation** → `models/task.py` dataclass in memory dict
6. **Response** → Handler formats and displays result

## Complexity Tracking

> No constitution violations requiring justification. Design adheres to all principles.

| Check | Status | Notes |
|-------|--------|-------|
| External dependencies | PASS | stdlib only |
| Code complexity | PASS | Simple layered architecture |
| Performance | PASS | In-memory operations trivially <1ms |
| Modularity | PASS | 3 clear layers: models, services, cli |
