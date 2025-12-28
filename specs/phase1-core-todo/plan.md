# Implementation Plan: Phase 1 - Core Todo Console Application

**Branch**: `phase1-core-todo` | **Date**: 2025-12-27 | **Spec**: [spec.md](./spec.md)
**Constitution**: v1.0.0 | **Status**: Draft - Awaiting Approval

---

## Summary

Phase 1 implements an in-memory Python console application for single-user task management. The architecture follows clean architecture principles with clear separation between domain logic, application services, and presentation (CLI). No external dependencies beyond Python standard library.

**Technical Approach**:
- Pure Python with dataclasses for the domain model
- Service layer pattern for business operations
- Simple menu-driven CLI using standard input/output
- In-memory list storage with sequential ID generation

---

## Technical Context

| Aspect | Decision |
|--------|----------|
| **Language/Version** | Python 3.11+ |
| **Primary Dependencies** | None (stdlib only) |
| **Storage** | In-memory (Python list) |
| **Testing** | pytest (dev dependency only) |
| **Target Platform** | Cross-platform CLI (Windows, macOS, Linux) |
| **Project Type** | Single module application |
| **Performance Goals** | Instant response (<100ms for any operation) |
| **Constraints** | No external runtime dependencies |
| **Scale/Scope** | Single user, hundreds of tasks max |

---

## Constitution Check

| Principle | Status | Evidence |
|-----------|--------|----------|
| **SDD Workflow** | PASS | Spec approved → Plan (this doc) → Tasks → Implement |
| **No Feature Invention** | PASS | Only features from spec.md implemented |
| **Phase Isolation** | PASS | No DB, no API, no auth, no file I/O |
| **Clean Architecture** | PASS | Domain → Service → Presentation layers |
| **Technology Constraints** | PASS | Python only, no external deps |
| **Stateless Services** | N/A | Single-process in-memory app |
| **Testing Requirements** | PASS | pytest for unit/integration tests |

---

## Architecture Overview

### Layer Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                        │
│                         (cli.py)                             │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐ │
│   │  Menu       │  │  Input      │  │  Output             │ │
│   │  Handler    │  │  Validator  │  │  Formatter          │ │
│   └─────────────┘  └─────────────┘  └─────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                         │
│                      (service.py)                            │
│   ┌─────────────────────────────────────────────────────┐   │
│   │                  TaskService                         │   │
│   │  - add_task(title) -> Task                          │   │
│   │  - get_all_tasks() -> List[Task]                    │   │
│   │  - get_task(id) -> Task | None                      │   │
│   │  - update_task(id, title) -> Task                   │   │
│   │  - delete_task(id) -> bool                          │   │
│   │  - mark_complete(id) -> Task                        │   │
│   │  - mark_incomplete(id) -> Task                      │   │
│   └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      DOMAIN LAYER                            │
│                      (models.py)                             │
│   ┌─────────────────────────────────────────────────────┐   │
│   │                     Task                             │   │
│   │  - id: int                                          │   │
│   │  - title: str                                       │   │
│   │  - completed: bool                                  │   │
│   │  - created_at: datetime                             │   │
│   └─────────────────────────────────────────────────────┘   │
│   ┌─────────────────────────────────────────────────────┐   │
│   │                  Exceptions                          │   │
│   │  - TaskNotFoundError                                │   │
│   │  - ValidationError                                  │   │
│   └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                   INFRASTRUCTURE LAYER                       │
│                     (repository.py)                          │
│   ┌─────────────────────────────────────────────────────┐   │
│   │              InMemoryTaskRepository                  │   │
│   │  - _tasks: List[Task]                               │   │
│   │  - _next_id: int                                    │   │
│   │  - add(task) -> Task                                │   │
│   │  - get(id) -> Task | None                           │   │
│   │  - get_all() -> List[Task]                          │   │
│   │  - update(task) -> Task                             │   │
│   │  - delete(id) -> bool                               │   │
│   └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Dependency Flow

```
cli.py ──depends on──▶ service.py ──depends on──▶ repository.py
                            │                           │
                            ▼                           ▼
                       models.py ◀──────────────────────┘
```

**Key Rules:**
- Domain layer (models.py) has ZERO dependencies on other layers
- Each layer only depends on layers below it
- CLI never directly accesses repository
- All business rules live in service layer

---

## Project Structure

```
todo-app/
├── src/
│   └── todo/
│       ├── __init__.py          # Package marker
│       ├── models.py            # Domain: Task dataclass, exceptions
│       ├── repository.py        # Infrastructure: InMemoryTaskRepository
│       ├── service.py           # Application: TaskService
│       └── cli.py               # Presentation: Menu, I/O handling
│
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_models.py       # Task creation, validation
│   │   ├── test_repository.py   # Repository CRUD operations
│   │   └── test_service.py      # Service business logic
│   │
│   └── integration/
│       ├── __init__.py
│       └── test_cli.py          # End-to-end CLI flows
│
├── main.py                      # Entry point: python main.py
├── pyproject.toml               # Project config, pytest settings
└── README.md                    # Basic usage instructions
```

**Structure Decision**: Single project layout chosen because:
- Phase 1 is a simple console app
- No frontend/backend separation needed
- No API layer
- Minimal complexity per constitution

---

## Component Specifications

### 1. Domain Layer (models.py)

#### Task Dataclass

```python
@dataclass
class Task:
    id: int
    title: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
```

#### Exceptions

| Exception | When Raised | Message Format |
|-----------|-------------|----------------|
| `TaskNotFoundError` | Task ID doesn't exist | "Task not found with ID: {id}" |
| `ValidationError` | Invalid input data | Specific validation message |

#### Validation Rules

| Rule | Implementation |
|------|----------------|
| Title not empty | `title.strip()` must be non-empty |
| Title max length | `len(title) <= 200` |
| ID positive | `id > 0` (enforced by repository) |

---

### 2. Infrastructure Layer (repository.py)

#### InMemoryTaskRepository

| Method | Signature | Description |
|--------|-----------|-------------|
| `add` | `(title: str) -> Task` | Creates task with next ID |
| `get` | `(id: int) -> Task \| None` | Returns task or None |
| `get_all` | `() -> List[Task]` | Returns all tasks (copy) |
| `update` | `(task: Task) -> Task` | Updates existing task |
| `delete` | `(id: int) -> bool` | Removes task, returns success |

#### ID Generation

```python
class InMemoryTaskRepository:
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, title: str) -> Task:
        task = Task(id=self._next_id, title=title)
        self._next_id += 1  # Never decrements, even after delete
        self._tasks.append(task)
        return task
```

---

### 3. Application Layer (service.py)

#### TaskService

| Method | Signature | Description | Errors |
|--------|-----------|-------------|--------|
| `add_task` | `(title: str) -> Task` | Validates and creates task | `ValidationError` |
| `get_all_tasks` | `() -> List[Task]` | Returns all tasks | None |
| `get_task` | `(id: int) -> Task` | Gets single task | `TaskNotFoundError` |
| `update_task` | `(id: int, title: str) -> Task` | Updates task title | `TaskNotFoundError`, `ValidationError` |
| `delete_task` | `(id: int) -> None` | Deletes task | `TaskNotFoundError` |
| `mark_complete` | `(id: int) -> Task` | Sets completed=True | `TaskNotFoundError` |
| `mark_incomplete` | `(id: int) -> Task` | Sets completed=False | `TaskNotFoundError` |

#### Validation Logic (in service)

```python
def _validate_title(self, title: str) -> str:
    title = title.strip()
    if not title:
        raise ValidationError("Task title cannot be empty")
    if len(title) > 200:
        raise ValidationError("Task title cannot exceed 200 characters")
    return title
```

---

### 4. Presentation Layer (cli.py)

#### Menu Structure

```
==============================
    TODO LIST APPLICATION
==============================

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter your choice (1-7):
```

#### Input Handling

| Input Type | Validation | Error Message |
|------------|------------|---------------|
| Menu choice | Must be 1-7 | "Invalid choice. Please enter a number between 1 and 7." |
| Non-numeric | Catch ValueError | "Invalid input. Please enter a number." |
| Task ID | Must be positive int | "Invalid input. Please enter a number." |
| Task title | Delegated to service | Service exception message |

#### Output Formatting

**Task List Display:**
```
ID  | Status | Title                          | Created
----|--------|--------------------------------|--------------------
1   | [ ]    | Buy groceries                  | 2025-12-27 10:30
2   | [X]    | Call dentist                   | 2025-12-27 09:15
```

**Success Messages:**
- Add: `"Task added successfully (ID: {id})"`
- Update: `"Task {id} updated successfully"`
- Delete: `"Task {id} deleted successfully"`
- Complete: `"Task {id} marked as complete"`
- Incomplete: `"Task {id} marked as incomplete"`

**Informational Messages:**
- Already complete: `"Task {id} is already complete"`
- Already incomplete: `"Task {id} is already incomplete"`
- Empty list: `"No tasks found."`

---

## Entry Point (main.py)

```python
#!/usr/bin/env python3
"""Evolution of Todo - Phase 1: Core Console Application"""

from src.todo.cli import TodoCLI
from src.todo.service import TaskService
from src.todo.repository import InMemoryTaskRepository


def main():
    repository = InMemoryTaskRepository()
    service = TaskService(repository)
    cli = TodoCLI(service)
    cli.run()


if __name__ == "__main__":
    main()
```

---

## Error Handling Strategy

### Exception Hierarchy

```
Exception
└── TodoAppError (base)
    ├── TaskNotFoundError
    └── ValidationError
```

### Handling by Layer

| Layer | Responsibility |
|-------|----------------|
| **Domain** | Define exception types |
| **Service** | Raise domain exceptions |
| **CLI** | Catch and display user-friendly messages |

### Ctrl+C Handling

```python
def run(self):
    try:
        while True:
            self._display_menu()
            self._handle_choice()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
```

---

## Testing Strategy

### Unit Tests

| Module | Test Focus | Coverage Target |
|--------|------------|-----------------|
| `test_models.py` | Task creation, field defaults | 100% |
| `test_repository.py` | CRUD ops, ID generation | 100% |
| `test_service.py` | Business logic, validation | 100% |

### Integration Tests

| Test | Description |
|------|-------------|
| `test_add_view_flow` | Add task, verify in list |
| `test_full_crud_cycle` | Add → Update → Complete → Delete |
| `test_error_scenarios` | Invalid inputs, not found errors |

### Test Commands

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src/todo --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_service.py -v
```

---

## Dependencies

### Runtime Dependencies

**None** - Python standard library only:
- `dataclasses` - Task model
- `datetime` - Timestamps
- `typing` - Type hints

### Development Dependencies

```toml
[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-cov>=4.0.0",
]
```

---

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Data loss on exit | Medium | Warn user on exit (per spec) |
| Large task lists slow display | Low | Unlikely in Phase 1 scope |
| Input encoding issues | Low | Use UTF-8, handle gracefully |

---

## Definition of Done (Plan Phase)

- [x] Architecture follows clean architecture principles
- [x] All layers have clear responsibilities
- [x] No external runtime dependencies
- [x] Testing strategy defined
- [x] Error handling strategy defined
- [x] Constitution compliance verified
- [x] No references to future phases

---

## Next Steps

Upon approval of this plan:
1. Run `/sp.tasks` to generate implementation tasks
2. Tasks will break down each component into testable units
3. Implementation follows Red-Green-Refactor per constitution

---

**Plan Version**: 1.0.0
**Author**: Agent
**Requires Approval**: Yes - Tasks phase cannot begin without explicit approval
