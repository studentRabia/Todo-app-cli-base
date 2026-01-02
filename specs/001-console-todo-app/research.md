# Research: In-Memory Python Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Phase**: 0 - Research & Discovery

## Research Summary

This document captures technology decisions, best practices, and design rationale for the Phase I console todo application.

---

## 1. Python Version & Package Management

### Decision
Use **Python 3.13+** with **UV** as the package manager.

### Rationale
- UV provides fast, reliable dependency management
- Python 3.13 offers improved performance and modern typing features
- Dataclasses are part of stdlib since Python 3.7 (no external dependencies)
- Constitution requires Python 3.x with no unapproved libraries

### Alternatives Considered
| Option | Pros | Cons | Decision |
|--------|------|------|----------|
| Python 3.11 | Stable, widely available | Older version | Rejected - user specified 3.13+ |
| Poetry | Mature tooling | Slower, more complex | Rejected - UV preferred per user |
| pip only | Simple | No lockfile | Rejected - UV provides better DX |

---

## 2. Data Storage Approach

### Decision
Use **in-memory dictionary** (`Dict[int, Task]`) with auto-incrementing ID counter.

### Rationale
- Constitution mandates in-memory only for Phase I
- Dictionary provides O(1) lookup by ID
- Simple counter (`next_id: int`) ensures unique IDs
- IDs never reused after deletion (per spec assumption)

### Alternatives Considered
| Option | Pros | Cons | Decision |
|--------|------|------|----------|
| List[Task] | Ordered | O(n) lookup by ID | Rejected - dict is faster |
| Dict[int, Task] | O(1) lookup | Unordered | **Selected** |
| SQLite in-memory | SQL features | External dependency | Rejected - stdlib only |

---

## 3. Data Model Design

### Decision
Use **Python dataclass** for Task entity with four fields.

### Rationale
- Dataclasses provide clean, immutable-like structures
- Type hints enable better IDE support and documentation
- Part of Python stdlib (no external dependencies)
- Supports default values for optional fields

### Task Fields
```python
@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

### Alternatives Considered
| Option | Pros | Cons | Decision |
|--------|------|------|----------|
| Plain dict | Flexible | No type safety | Rejected - harder to maintain |
| NamedTuple | Immutable | Cannot modify fields | Rejected - need mutability |
| dataclass | Type hints, defaults | Mutable by default | **Selected** |
| Pydantic | Validation built-in | External dependency | Rejected - stdlib only |

---

## 4. Application Architecture

### Decision
Use **three-layer architecture**: Models, Services, CLI.

### Rationale
- Constitution Principle II requires modularity for future phases
- Separation enables unit testing of business logic
- CLI layer can be replaced with web API in Phase II
- Clear responsibility boundaries

### Layer Responsibilities
| Layer | Responsibility | Future Phase Impact |
|-------|----------------|---------------------|
| models/ | Data structures | Reused in all phases |
| services/ | Business logic | Reused, add persistence |
| cli/ | User interface | Replaced by web/API |

---

## 5. CLI Design Pattern

### Decision
Use **REPL-style main loop** with numbered menu options.

### Rationale
- Simple, intuitive for console applications
- Matches spec requirement for "menu-driven interface"
- Easy to test with stdin/stdout mocking
- Graceful exit handling

### Menu Structure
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

---

## 6. Error Handling Strategy

### Decision
Use **try-except with user-friendly messages** at CLI layer.

### Rationale
- Spec requires "graceful error handling"
- Service layer raises specific exceptions
- CLI layer catches and displays friendly messages
- Never expose stack traces to users

### Error Categories
| Category | Example | Response |
|----------|---------|----------|
| Invalid menu choice | "7" or "abc" | "Invalid choice. Please enter 1-6." |
| Invalid ID format | "abc" for task ID | "Please enter a valid number." |
| Task not found | ID doesn't exist | "Task with ID X not found." |
| Empty required field | Empty title | "Title cannot be empty." |

---

## 7. Testing Strategy

### Decision
Use **pytest** with unit tests for services and integration tests for CLI.

### Rationale
- pytest is the de-facto Python testing standard
- Installable via UV with no issues
- Supports fixtures, mocking, coverage reports
- Constitution requires 80% minimum coverage

### Test Coverage Plan
| Component | Test Type | Coverage Target |
|-----------|-----------|-----------------|
| models/task.py | Unit | 100% |
| services/task_service.py | Unit | 100% |
| cli/handlers.py | Integration | 80% |
| main.py | Integration | 80% |

---

## 8. Cross-Platform Compatibility

### Decision
Use **standard library only** to ensure cross-platform compatibility.

### Rationale
- Python is inherently cross-platform
- No platform-specific code paths needed
- Console I/O works identically on all platforms
- WSL 2 runs standard Linux Python

### Platform Notes
| Platform | Setup | Notes |
|----------|-------|-------|
| Linux | `uv run python src/main.py` | Native |
| macOS | `uv run python src/main.py` | Native |
| Windows | WSL 2 recommended | Document in README |

---

## 9. Code Style & Quality

### Decision
Follow **PEP8** with optional type hints throughout.

### Rationale
- Constitution Principle V mandates PEP8
- Type hints improve maintainability
- ruff or black can be used for formatting
- docstrings for public functions

### Style Guidelines
- 4-space indentation
- 79-character line limit (or 88 for black)
- snake_case for functions and variables
- PascalCase for classes
- Type hints on all public functions

---

## Resolved Clarifications

All technical decisions have been made. No NEEDS CLARIFICATION items remain.

| Item | Resolution |
|------|------------|
| Python version | 3.13+ per user specification |
| Package manager | UV per user specification |
| Storage approach | In-memory dict (constitution constraint) |
| Testing framework | pytest (widely adopted, stdlib-like) |
| External libraries | None allowed (constitution constraint) |

---

## Next Steps

1. **Phase 1**: Create data-model.md with entity definitions
2. **Phase 1**: Create contracts/ with CLI interface specification
3. **Phase 1**: Create quickstart.md with setup and run instructions
4. **Phase 2**: Generate tasks.md via `/sp.tasks`
