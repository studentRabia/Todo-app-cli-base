# Tasks: In-Memory Python Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/cli-interface.md, quickstart.md

**Tests**: Tests are included per Constitution Principle VI (80% minimum coverage).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, etc.)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths based on plan.md structure

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Create project structure, configure environment, and establish foundation.

- [ ] T001 Create project directory structure: src/, src/models/, src/services/, src/cli/, tests/, tests/unit/, tests/integration/ per plan.md
- [ ] T002 Create pyproject.toml with project metadata, Python 3.13+ requirement, and pytest dependency
- [ ] T003 [P] Create src/__init__.py with package docstring
- [ ] T004 [P] Create src/models/__init__.py with package docstring
- [ ] T005 [P] Create src/services/__init__.py with package docstring
- [ ] T006 [P] Create src/cli/__init__.py with package docstring
- [ ] T007 [P] Create tests/__init__.py
- [ ] T008 [P] Create tests/unit/__init__.py
- [ ] T009 [P] Create tests/integration/__init__.py
- [ ] T010 [P] Create .gitignore with Python patterns (__pycache__, .pytest_cache, *.pyc, .venv, etc.)

**Checkpoint**: Project structure ready - run `uv sync` to verify environment.

---

## Phase 2: Foundational (Core Components - Blocks All User Stories)

**Purpose**: Implement Task model and TaskService that ALL user stories depend on.

**CRITICAL**: No user story work can begin until this phase is complete.

### Task Model (Shared by all stories)

- [ ] T011 Create Task dataclass in src/models/task.py with fields: id (int), title (str), description (str=""), completed (bool=False)
- [ ] T012 [P] Create unit test for Task dataclass in tests/unit/test_task.py - verify default values and field types

### TaskService Foundation (Shared by all stories)

- [ ] T013 Create TaskService class skeleton in src/services/task_service.py with in-memory storage (Dict[int, Task]) and next_id counter
- [ ] T014 [P] Create unit test file tests/unit/test_task_service.py with test fixtures for TaskService

**Checkpoint**: Foundation ready - Task model and TaskService base exist. User story implementation can now begin.

---

## Phase 3: User Story 1 - Add New Task (Priority: P1)

**Goal**: Users can add tasks with title and description, receiving unique IDs.

**Independent Test**: Run app → select "add task" → enter title/description → verify task created with unique ID.

**Depends on**: Phase 2 (Task model, TaskService base)

### Tests for User Story 1

- [ ] T015 [P] [US1] Write unit test for TaskService.add_task() in tests/unit/test_task_service.py - verify task creation with title, description, auto-ID, default incomplete status
- [ ] T016 [P] [US1] Write unit test for TaskService.add_task() validation in tests/unit/test_task_service.py - empty title raises ValueError

### Implementation for User Story 1

- [ ] T017 [US1] Implement TaskService.add_task(title, description) method in src/services/task_service.py - creates Task, assigns next_id, stores in dict, returns Task
- [ ] T018 [US1] Implement title validation in TaskService.add_task() - raise ValueError if title is empty or whitespace-only
- [ ] T019 [US1] Create handle_add() function in src/cli/handlers.py - prompts for title/description, calls TaskService.add_task(), displays confirmation
- [ ] T020 [US1] Add error handling in handle_add() for empty title - display "Error: Title cannot be empty."

**Checkpoint**: User Story 1 complete. Users can add tasks. Test by running app and adding a task.

---

## Phase 4: User Story 2 - View/List Tasks (Priority: P1)

**Goal**: Users can view all tasks with ID, title, description, and status indicator.

**Independent Test**: Add tasks → select "list tasks" → verify all tasks displayed with correct format.

**Depends on**: Phase 2 (foundational), US1 helpful for testing but not required

### Tests for User Story 2

- [ ] T021 [P] [US2] Write unit test for TaskService.list_tasks() in tests/unit/test_task_service.py - verify returns all tasks as list
- [ ] T022 [P] [US2] Write unit test for TaskService.list_tasks() empty case in tests/unit/test_task_service.py - verify returns empty list

### Implementation for User Story 2

- [ ] T023 [US2] Implement TaskService.list_tasks() method in src/services/task_service.py - returns list of all Task objects
- [ ] T024 [US2] Create handle_list() function in src/cli/handlers.py - calls TaskService.list_tasks(), formats output with [ID] [status] title + description
- [ ] T025 [US2] Add empty list handling in handle_list() - display "No tasks yet. Add one with option 1!"
- [ ] T026 [US2] Add status indicator formatting in handle_list() - [ ] for incomplete, [x] for complete

**Checkpoint**: User Stories 1 & 2 complete. Users can add and view tasks. This is the MVP!

---

## Phase 5: User Story 3 - Mark Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status by ID.

**Independent Test**: Add task → mark complete → list tasks → verify status changed → mark incomplete → verify toggled.

**Depends on**: Phase 2 (foundational)

### Tests for User Story 3

- [ ] T027 [P] [US3] Write unit test for TaskService.toggle_complete() in tests/unit/test_task_service.py - verify status flips from False to True and back
- [ ] T028 [P] [US3] Write unit test for TaskService.toggle_complete() error case in tests/unit/test_task_service.py - verify KeyError for non-existent ID

### Implementation for User Story 3

- [ ] T029 [US3] Implement TaskService.get_task(task_id) method in src/services/task_service.py - returns Task or None
- [ ] T030 [US3] Implement TaskService.toggle_complete(task_id) method in src/services/task_service.py - flips completed status, raises KeyError if not found
- [ ] T031 [US3] Create handle_complete() function in src/cli/handlers.py - prompts for ID, calls toggle_complete(), displays confirmation
- [ ] T032 [US3] Add error handling in handle_complete() - display "Error: Task with ID {id} not found." for KeyError
- [ ] T033 [US3] Add input validation in handle_complete() - display "Error: Please enter a valid number." for non-numeric input

**Checkpoint**: User Story 3 complete. Users can toggle task status.

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Users can update title and/or description of existing tasks.

**Independent Test**: Add task → update title → list tasks → verify changed → update description → verify changed.

**Depends on**: Phase 2 (foundational)

### Tests for User Story 4

- [ ] T034 [P] [US4] Write unit test for TaskService.update_task() in tests/unit/test_task_service.py - verify title and description update
- [ ] T035 [P] [US4] Write unit test for TaskService.update_task() partial update in tests/unit/test_task_service.py - verify None preserves current value
- [ ] T036 [P] [US4] Write unit test for TaskService.update_task() error cases in tests/unit/test_task_service.py - KeyError for missing ID, ValueError for empty title

### Implementation for User Story 4

- [ ] T037 [US4] Implement TaskService.update_task(task_id, title, description) method in src/services/task_service.py - updates specified fields, None means keep current
- [ ] T038 [US4] Add validation in TaskService.update_task() - raise ValueError if new title is empty/whitespace
- [ ] T039 [US4] Create handle_update() function in src/cli/handlers.py - prompts for ID, shows current values, prompts for new values (Enter to keep), calls update_task()
- [ ] T040 [US4] Add error handling in handle_update() - display appropriate errors for invalid ID, not found, empty title

**Checkpoint**: User Story 4 complete. Users can update task details.

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Users can delete tasks by ID.

**Independent Test**: Add task → note ID → delete → list tasks → verify task removed.

**Depends on**: Phase 2 (foundational)

### Tests for User Story 5

- [ ] T041 [P] [US5] Write unit test for TaskService.delete_task() in tests/unit/test_task_service.py - verify task removed from storage
- [ ] T042 [P] [US5] Write unit test for TaskService.delete_task() error case in tests/unit/test_task_service.py - verify KeyError for non-existent ID

### Implementation for User Story 5

- [ ] T043 [US5] Implement TaskService.delete_task(task_id) method in src/services/task_service.py - removes task, raises KeyError if not found
- [ ] T044 [US5] Create handle_delete() function in src/cli/handlers.py - prompts for ID, calls delete_task(), displays confirmation with task title
- [ ] T045 [US5] Add error handling in handle_delete() - display appropriate errors for invalid ID format and not found

**Checkpoint**: User Story 5 complete. All CRUD operations available.

---

## Phase 8: User Story 6 - Application Navigation (Priority: P3)

**Goal**: Users can navigate via menu and exit gracefully.

**Independent Test**: Start app → verify menu displays → enter invalid choice → verify error → select exit → verify clean termination.

**Depends on**: All previous user stories for menu options to work

### Tests for User Story 6

- [ ] T046 [P] [US6] Write integration test for menu display in tests/integration/test_cli.py - verify all 6 options shown
- [ ] T047 [P] [US6] Write integration test for invalid choice handling in tests/integration/test_cli.py - verify error message and menu re-display

### Implementation for User Story 6

- [ ] T048 [US6] Create display_menu() function in src/cli/menu.py - prints formatted menu with all 6 options
- [ ] T049 [US6] Create get_user_choice() function in src/cli/menu.py - reads input, validates 1-6, returns choice or None for invalid
- [ ] T050 [US6] Create handle_exit() function in src/cli/handlers.py - prints farewell message
- [ ] T051 [US6] Create main loop in src/main.py - displays menu, routes choice to handlers, handles invalid input, loops until exit
- [ ] T052 [US6] Add error message for invalid menu choice in src/main.py - display "Invalid choice. Please enter 1-6."

**Checkpoint**: User Story 6 complete. Application is fully navigable with graceful exit.

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Documentation, testing, and final validation.

- [ ] T053 Create README.md with installation instructions (UV setup), usage examples, and feature list
- [ ] T054 [P] Add WSL 2 setup instructions to README.md for Windows users
- [ ] T055 [P] Run pytest with coverage report - verify minimum 80% coverage in tests/
- [ ] T056 [P] Run PEP8 linter (ruff or flake8) on src/ - fix any style violations
- [ ] T057 Perform full demo workflow: add → list → complete → update → delete → exit - verify all operations
- [ ] T058 [P] Add docstrings to all public functions in src/services/task_service.py
- [ ] T059 [P] Add docstrings to all handler functions in src/cli/handlers.py

---

## Dependencies & Execution Order

### Phase Dependencies

```text
Phase 1 (Setup)
    │
    ▼
Phase 2 (Foundational) ─── BLOCKS ALL USER STORIES
    │
    ├──────────────────────────────────────────┐
    │                                          │
    ▼                                          ▼
Phase 3 (US1: Add)                    Phase 4 (US2: List)
    │                                          │
    └──────────────┬───────────────────────────┘
                   │
    ┌──────────────┼──────────────┬──────────────┐
    │              │              │              │
    ▼              ▼              ▼              │
Phase 5       Phase 6        Phase 7            │
(US3: Toggle) (US4: Update)  (US5: Delete)      │
    │              │              │              │
    └──────────────┴──────────────┴──────────────┘
                   │
                   ▼
            Phase 8 (US6: Navigation)
                   │
                   ▼
            Phase 9 (Polish)
```

### User Story Dependencies

| Story | Can Start After | Dependencies |
|-------|-----------------|--------------|
| US1 (Add) | Phase 2 | Task model, TaskService base |
| US2 (List) | Phase 2 | Task model, TaskService base |
| US3 (Toggle) | Phase 2 | Task model, TaskService base |
| US4 (Update) | Phase 2 | Task model, TaskService base |
| US5 (Delete) | Phase 2 | Task model, TaskService base |
| US6 (Navigation) | US1-US5 | All handlers must exist for menu routing |

### Within Each User Story

1. Tests MUST be written first (per Constitution Principle VI)
2. Run tests to verify they FAIL (red phase)
3. Implement functionality to make tests pass (green phase)
4. Mark story complete when checkpoint passes

---

## Parallel Opportunities

### Phase 1: All init files (T003-T010) can run in parallel

```bash
# Parallel: Create all __init__.py files
T003: src/__init__.py
T004: src/models/__init__.py
T005: src/services/__init__.py
T006: src/cli/__init__.py
T007: tests/__init__.py
T008: tests/unit/__init__.py
T009: tests/integration/__init__.py
T010: .gitignore
```

### Phase 2: Test file creation parallel with model

```bash
# After T011 (Task model):
T012: Unit test for Task (parallel)
T014: Test fixtures (parallel)
```

### User Story Phases: Tests in parallel, then sequential implementation

```bash
# Each user story phase:
# First: Write tests in parallel (T0XX [P] [USn])
# Then: Sequential implementation (T0XX [USn])
```

---

## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (List Tasks)
5. **STOP and VALIDATE**: Test adding and viewing tasks
6. This is your **MVP** - a working todo app!

### Incremental Delivery

| Increment | Stories | Capability Added |
|-----------|---------|------------------|
| MVP | US1 + US2 | Add and view tasks |
| +1 | US3 | Toggle completion status |
| +2 | US4 | Update task details |
| +3 | US5 | Delete tasks |
| Complete | US6 | Full navigation and exit |

### Task Execution Command

```bash
# Run tests for a specific user story
uv run pytest tests/unit/test_task_service.py -v -k "add"

# Run all tests with coverage
uv run pytest --cov=src --cov-report=term-missing

# Run the application
uv run python -m src.main
```

---

## Summary

| Phase | Tasks | Stories | Parallel Tasks |
|-------|-------|---------|----------------|
| 1. Setup | T001-T010 | - | 8 |
| 2. Foundational | T011-T014 | - | 2 |
| 3. US1: Add | T015-T020 | US1 | 2 |
| 4. US2: List | T021-T026 | US2 | 2 |
| 5. US3: Toggle | T027-T033 | US3 | 2 |
| 6. US4: Update | T034-T040 | US4 | 3 |
| 7. US5: Delete | T041-T045 | US5 | 2 |
| 8. US6: Navigation | T046-T052 | US6 | 2 |
| 9. Polish | T053-T059 | - | 5 |
| **Total** | **59** | **6** | **28** |

**MVP Scope**: Phases 1-4 (T001-T026) = 26 tasks
