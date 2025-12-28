# Tasks: Phase 1 - Core Todo Console Application

**Input**: `specs/phase1-core-todo/spec.md`, `specs/phase1-core-todo/plan.md`
**Constitution**: v1.0.0
**Status**: Draft - Awaiting Approval

---

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1-US7, or SETUP/FOUND)
- All tasks include explicit references to spec and plan sections

---

## Phase 1: Setup

**Purpose**: Project initialization and directory structure

---

### T001 - Create Project Directory Structure

**ID**: T001
**Story**: SETUP
**Parallel**: No (must be first)

**Description**: Create the project directory structure as defined in the implementation plan.

**Preconditions**: None

**Expected Output**:
```
todo-app/
├── src/
│   └── todo/
│       └── __init__.py
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   └── __init__.py
│   └── integration/
│       └── __init__.py
├── main.py (empty placeholder)
└── pyproject.toml
```

**References**:
- Plan: "Project Structure" section
- Spec: N/A (infrastructure)

**Acceptance Criteria**:
- [ ] All directories exist
- [ ] All `__init__.py` files created (can be empty)
- [ ] `main.py` exists as empty placeholder

---

### T002 - Create pyproject.toml Configuration

**ID**: T002
**Story**: SETUP
**Parallel**: Yes (after T001)

**Description**: Create the project configuration file with Python version, project metadata, and pytest dev dependency.

**Preconditions**: T001 complete

**Expected Output**: `pyproject.toml` with:
- Project name: `todo-app`
- Python version: `>=3.11`
- Dev dependencies: `pytest>=7.0.0`, `pytest-cov>=4.0.0`

**References**:
- Plan: "Technical Context" section, "Dependencies" section
- Spec: NFR-003 (Python 3.11+)

**Acceptance Criteria**:
- [ ] `pyproject.toml` exists with valid TOML syntax
- [ ] Python 3.11+ requirement specified
- [ ] pytest listed as dev dependency
- [ ] `pip install -e ".[dev]"` succeeds

---

## Phase 2: Foundational (Domain & Infrastructure)

**Purpose**: Core infrastructure that MUST be complete before user stories

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

---

### T003 - Implement Task Dataclass (Domain Model)

**ID**: T003
**Story**: FOUND
**Parallel**: Yes (with T004)

**Description**: Create the `Task` dataclass in `src/todo/models.py` with all fields and default values.

**Preconditions**: T001 complete

**Expected Output**: `src/todo/models.py` containing:
```python
@dataclass
class Task:
    id: int
    title: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
```

**References**:
- Spec: "Task Data Model" section - fields: id, title, completed, created_at
- Plan: "Domain Layer (models.py)" section

**Acceptance Criteria**:
- [ ] Task dataclass with 4 fields
- [ ] `completed` defaults to `False`
- [ ] `created_at` auto-generates current datetime
- [ ] Type hints on all fields

---

### T004 - Implement Custom Exceptions

**ID**: T004
**Story**: FOUND
**Parallel**: Yes (with T003)

**Description**: Create custom exception classes in `src/todo/models.py`.

**Preconditions**: T001 complete

**Expected Output**: `src/todo/models.py` additions:
```python
class TodoAppError(Exception):
    """Base exception for Todo application"""
    pass

class TaskNotFoundError(TodoAppError):
    """Raised when task ID doesn't exist"""
    pass

class ValidationError(TodoAppError):
    """Raised when input validation fails"""
    pass
```

**References**:
- Spec: "Edge Cases" section - error messages
- Plan: "Exception Hierarchy" section

**Acceptance Criteria**:
- [ ] `TodoAppError` base class exists
- [ ] `TaskNotFoundError` inherits from `TodoAppError`
- [ ] `ValidationError` inherits from `TodoAppError`
- [ ] Docstrings on all exception classes

---

### T005 - Implement InMemoryTaskRepository

**ID**: T005
**Story**: FOUND
**Parallel**: No (depends on T003)

**Description**: Create the repository class in `src/todo/repository.py` with in-memory storage and sequential ID generation.

**Preconditions**: T003 complete (Task dataclass needed)

**Expected Output**: `src/todo/repository.py` containing:
- `InMemoryTaskRepository` class
- `_tasks: List[Task]` internal storage
- `_next_id: int` counter (starts at 1)
- Methods: `add()`, `get()`, `get_all()`, `update()`, `delete()`

**References**:
- Spec: "Constraints" - ID Generation rules (sequential, never reused)
- Plan: "Infrastructure Layer (repository.py)" section

**Acceptance Criteria**:
- [ ] Repository initializes with empty list and `_next_id = 1`
- [ ] `add()` creates task with current `_next_id`, then increments
- [ ] `get()` returns `Task | None`
- [ ] `get_all()` returns copy of list (not reference)
- [ ] `update()` modifies task in place
- [ ] `delete()` removes task, returns `bool`
- [ ] IDs never reused after deletion

---

### T006 - Write Unit Tests for Domain Model

**ID**: T006
**Story**: FOUND
**Parallel**: Yes (with T007)

**Description**: Create unit tests for Task dataclass in `tests/unit/test_models.py`.

**Preconditions**: T003, T004 complete

**Expected Output**: `tests/unit/test_models.py` with tests for:
- Task creation with all fields
- Default values (`completed=False`, `created_at` auto-set)
- Exception class inheritance

**References**:
- Spec: "Task Data Model" section
- Plan: "Testing Strategy" - Unit Tests table

**Acceptance Criteria**:
- [ ] Test Task creation with explicit values
- [ ] Test Task default values
- [ ] Test exception inheritance chain
- [ ] All tests pass with `pytest tests/unit/test_models.py`

---

### T007 - Write Unit Tests for Repository

**ID**: T007
**Story**: FOUND
**Parallel**: Yes (with T006)

**Description**: Create unit tests for InMemoryTaskRepository in `tests/unit/test_repository.py`.

**Preconditions**: T005 complete

**Expected Output**: `tests/unit/test_repository.py` with tests for:
- Add task returns Task with ID
- Get existing task returns Task
- Get non-existent task returns None
- Get all returns list copy
- Update modifies task
- Delete removes task
- ID never reused after delete

**References**:
- Spec: "Constraints" - ID Generation rules
- Plan: "Infrastructure Layer (repository.py)" section

**Acceptance Criteria**:
- [ ] Test all 5 repository methods
- [ ] Test sequential ID generation
- [ ] Test ID non-reuse after deletion
- [ ] All tests pass with `pytest tests/unit/test_repository.py`

---

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: User can add a new task with a title
**Independent Test**: Add a task and receive confirmation with ID

**References**:
- Spec: "User Story 1 - Add a New Task"
- Plan: "TaskService" - `add_task(title) -> Task`

---

### T008 - Implement TaskService.add_task()

**ID**: T008
**Story**: US1
**Parallel**: No

**Description**: Create `src/todo/service.py` with `TaskService` class and `add_task()` method including title validation.

**Preconditions**: T005 complete (repository needed)

**Expected Output**: `src/todo/service.py` containing:
- `TaskService` class with repository dependency
- `add_task(title: str) -> Task` method
- `_validate_title()` private method
- Raises `ValidationError` for empty/whitespace/too-long titles

**References**:
- Spec: US1 acceptance scenarios (empty, whitespace, >200 chars)
- Plan: "Application Layer (service.py)" - Validation Logic

**Acceptance Criteria**:
- [ ] `TaskService.__init__(self, repository)` accepts repository
- [ ] `add_task()` validates title before creating
- [ ] Empty string raises `ValidationError("Task title cannot be empty")`
- [ ] Whitespace-only raises `ValidationError("Task title cannot be empty")`
- [ ] >200 chars raises `ValidationError("Task title cannot exceed 200 characters")`
- [ ] Valid title creates and returns Task

---

### T009 - Write Unit Tests for TaskService.add_task()

**ID**: T009
**Story**: US1
**Parallel**: No (depends on T008)

**Description**: Create `tests/unit/test_service.py` with tests for add_task functionality.

**Preconditions**: T008 complete

**Expected Output**: `tests/unit/test_service.py` with tests for:
- Add valid task returns Task with ID
- Add empty title raises ValidationError
- Add whitespace-only raises ValidationError
- Add >200 char title raises ValidationError
- Title is trimmed before storage

**References**:
- Spec: US1 acceptance scenarios
- Plan: "Testing Strategy" - Unit Tests

**Acceptance Criteria**:
- [ ] All US1 acceptance scenarios covered
- [ ] Tests use mocked repository
- [ ] All tests pass with `pytest tests/unit/test_service.py`

---

## Phase 4: User Story 2 - View Tasks (Priority: P1)

**Goal**: User can view all tasks with ID, status, title, and timestamp
**Independent Test**: View empty list shows message; view populated list shows formatted table

**References**:
- Spec: "User Story 2 - View All Tasks"
- Plan: "TaskService" - `get_all_tasks() -> List[Task]`

---

### T010 - Implement TaskService.get_all_tasks()

**ID**: T010
**Story**: US2
**Parallel**: No (depends on T008)

**Description**: Add `get_all_tasks()` method to `TaskService`.

**Preconditions**: T008 complete (service file exists)

**Expected Output**: Method added to `src/todo/service.py`:
- `get_all_tasks() -> List[Task]` - returns all tasks from repository

**References**:
- Spec: US2 acceptance scenarios
- Plan: "Application Layer (service.py)" table

**Acceptance Criteria**:
- [ ] Returns list of all tasks
- [ ] Returns empty list when no tasks exist
- [ ] Order preserved (insertion order)

---

### T011 - Write Unit Tests for TaskService.get_all_tasks()

**ID**: T011
**Story**: US2
**Parallel**: No (depends on T010)

**Description**: Add tests for get_all_tasks to `tests/unit/test_service.py`.

**Preconditions**: T010 complete

**Expected Output**: Additional tests in `tests/unit/test_service.py`:
- Get all from empty repository returns empty list
- Get all returns all tasks in order

**References**:
- Spec: US2 acceptance scenarios
- Plan: "Testing Strategy"

**Acceptance Criteria**:
- [ ] Test empty repository case
- [ ] Test multiple tasks returned in order
- [ ] All tests pass

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: User can update a task's title by ID
**Independent Test**: Update existing task title and verify change

**References**:
- Spec: "User Story 3 - Update Task Title"
- Plan: "TaskService" - `update_task(id, title) -> Task`

---

### T012 - Implement TaskService.get_task() and update_task()

**ID**: T012
**Story**: US3
**Parallel**: No

**Description**: Add `get_task()` and `update_task()` methods to `TaskService`.

**Preconditions**: T010 complete

**Expected Output**: Methods added to `src/todo/service.py`:
- `get_task(id: int) -> Task` - raises `TaskNotFoundError` if not found
- `update_task(id: int, title: str) -> Task` - validates title, updates task

**References**:
- Spec: US3 acceptance scenarios (not found, empty title, >200 chars)
- Plan: "Application Layer (service.py)" table

**Acceptance Criteria**:
- [ ] `get_task()` returns task or raises `TaskNotFoundError`
- [ ] `update_task()` validates new title
- [ ] `update_task()` raises `TaskNotFoundError` for invalid ID
- [ ] `update_task()` raises `ValidationError` for invalid title
- [ ] Updated task returned with new title

---

### T013 - Write Unit Tests for update_task()

**ID**: T013
**Story**: US3
**Parallel**: No (depends on T012)

**Description**: Add tests for get_task and update_task to `tests/unit/test_service.py`.

**Preconditions**: T012 complete

**Expected Output**: Additional tests:
- Get existing task returns task
- Get non-existent task raises TaskNotFoundError
- Update existing task succeeds
- Update non-existent task raises TaskNotFoundError
- Update with invalid title raises ValidationError

**References**:
- Spec: US3 all 4 acceptance scenarios
- Plan: "Testing Strategy"

**Acceptance Criteria**:
- [ ] All US3 acceptance scenarios covered
- [ ] All tests pass

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: User can delete a task by ID
**Independent Test**: Delete task and verify it no longer appears in list

**References**:
- Spec: "User Story 4 - Delete Task"
- Plan: "TaskService" - `delete_task(id) -> None`

---

### T014 - Implement TaskService.delete_task()

**ID**: T014
**Story**: US4
**Parallel**: No

**Description**: Add `delete_task()` method to `TaskService`.

**Preconditions**: T012 complete

**Expected Output**: Method added to `src/todo/service.py`:
- `delete_task(id: int) -> None` - raises `TaskNotFoundError` if not found

**References**:
- Spec: US4 acceptance scenarios
- Plan: "Application Layer (service.py)" table

**Acceptance Criteria**:
- [ ] Deletes task from repository
- [ ] Raises `TaskNotFoundError` for invalid ID
- [ ] Returns None on success

---

### T015 - Write Unit Tests for delete_task()

**ID**: T015
**Story**: US4
**Parallel**: No (depends on T014)

**Description**: Add tests for delete_task to `tests/unit/test_service.py`.

**Preconditions**: T014 complete

**Expected Output**: Additional tests:
- Delete existing task succeeds
- Delete non-existent task raises TaskNotFoundError
- Deleted task not in get_all results

**References**:
- Spec: US4 all 3 acceptance scenarios
- Plan: "Testing Strategy"

**Acceptance Criteria**:
- [ ] All US4 acceptance scenarios covered
- [ ] All tests pass

---

## Phase 7: User Story 5 & 6 - Mark Complete/Incomplete (Priority: P2)

**Goal**: User can toggle task completion status
**Independent Test**: Mark task complete/incomplete and verify status change

**References**:
- Spec: "User Story 5 - Mark Task Complete", "User Story 6 - Mark Task Incomplete"
- Plan: "TaskService" - `mark_complete()`, `mark_incomplete()`

---

### T016 - Implement TaskService.mark_complete() and mark_incomplete()

**ID**: T016
**Story**: US5/US6
**Parallel**: No

**Description**: Add completion status toggle methods to `TaskService`.

**Preconditions**: T014 complete

**Expected Output**: Methods added to `src/todo/service.py`:
- `mark_complete(id: int) -> Task` - sets `completed=True`
- `mark_incomplete(id: int) -> Task` - sets `completed=False`
- Both raise `TaskNotFoundError` if not found
- Both return tuple `(Task, bool)` where bool indicates if status changed

**References**:
- Spec: US5/US6 acceptance scenarios (already complete/incomplete cases)
- Plan: "Application Layer (service.py)" table

**Acceptance Criteria**:
- [ ] `mark_complete()` sets `completed=True`
- [ ] `mark_incomplete()` sets `completed=False`
- [ ] Both raise `TaskNotFoundError` for invalid ID
- [ ] Return indicates whether status actually changed (for "already complete" messages)

---

### T017 - Write Unit Tests for mark_complete/mark_incomplete

**ID**: T017
**Story**: US5/US6
**Parallel**: No (depends on T016)

**Description**: Add tests for completion toggle methods to `tests/unit/test_service.py`.

**Preconditions**: T016 complete

**Expected Output**: Additional tests:
- Mark incomplete task complete succeeds
- Mark already complete task returns no-change indicator
- Mark complete task incomplete succeeds
- Mark already incomplete task returns no-change indicator
- Both raise TaskNotFoundError for invalid ID

**References**:
- Spec: US5/US6 all 6 acceptance scenarios
- Plan: "Testing Strategy"

**Acceptance Criteria**:
- [ ] All US5 acceptance scenarios covered
- [ ] All US6 acceptance scenarios covered
- [ ] All tests pass

---

## Phase 8: CLI Implementation

**Purpose**: Presentation layer connecting service to user interface

---

### T018 - Implement CLI Menu Display

**ID**: T018
**Story**: US7
**Parallel**: No

**Description**: Create `src/todo/cli.py` with `TodoCLI` class and menu display functionality.

**Preconditions**: T016 complete (all service methods available)

**Expected Output**: `src/todo/cli.py` containing:
- `TodoCLI` class with service dependency
- `_display_menu()` method showing numbered options 1-7
- Menu format matches spec exactly

**References**:
- Spec: "CLI Interaction Flow" - Main Menu section
- Plan: "Presentation Layer (cli.py)" - Menu Structure

**Acceptance Criteria**:
- [ ] Menu displays title banner
- [ ] 7 options displayed with numbers
- [ ] Prompt shows "Enter your choice (1-7):"
- [ ] Format matches spec exactly

---

### T019 - Implement CLI Input Handling

**ID**: T019
**Story**: US7
**Parallel**: No (depends on T018)

**Description**: Add input validation and menu choice routing to `TodoCLI`.

**Preconditions**: T018 complete

**Expected Output**: Additions to `src/todo/cli.py`:
- `_get_menu_choice() -> int` with validation
- `_get_task_id() -> int` with validation
- `_get_task_title() -> str` input method
- Error messages for invalid input per spec

**References**:
- Spec: "CLI Interaction Flow" - Interaction Rules
- Plan: "Input Handling" table

**Acceptance Criteria**:
- [ ] Non-numeric input shows "Invalid input. Please enter a number."
- [ ] Out-of-range choice shows "Invalid choice. Please enter a number between 1 and 7."
- [ ] Valid choice returns integer
- [ ] ID input validates as integer

---

### T020 - Implement CLI Add Task Handler

**ID**: T020
**Story**: US1
**Parallel**: No (depends on T019)

**Description**: Implement menu option 1 - Add Task in `TodoCLI`.

**Preconditions**: T019 complete

**Expected Output**: Method `_handle_add_task()`:
- Prompts for title
- Calls service.add_task()
- Displays success: "Task added successfully (ID: {id})"
- Catches ValidationError and displays message

**References**:
- Spec: US1 acceptance scenarios
- Plan: "Output Formatting" - Success Messages

**Acceptance Criteria**:
- [ ] Prompts "Enter task title: "
- [ ] Success message shows task ID
- [ ] ValidationError displayed to user (not stack trace)

---

### T021 - Implement CLI View Tasks Handler

**ID**: T021
**Story**: US2
**Parallel**: No (depends on T019)

**Description**: Implement menu option 2 - View Tasks in `TodoCLI`.

**Preconditions**: T019 complete

**Expected Output**: Method `_handle_view_tasks()`:
- Calls service.get_all_tasks()
- Displays formatted table with ID, Status, Title, Created
- Shows "No tasks found." for empty list

**References**:
- Spec: US2 acceptance scenarios, Display Format
- Plan: "Output Formatting" - Task List Display

**Acceptance Criteria**:
- [ ] Table header: ID | Status | Title | Created
- [ ] Status shows `[ ]` or `[X]`
- [ ] Empty list shows "No tasks found."
- [ ] Datetime formatted readably

---

### T022 - Implement CLI Update Task Handler

**ID**: T022
**Story**: US3
**Parallel**: No (depends on T019)

**Description**: Implement menu option 3 - Update Task in `TodoCLI`.

**Preconditions**: T019 complete

**Expected Output**: Method `_handle_update_task()`:
- Prompts for task ID
- Prompts for new title
- Calls service.update_task()
- Displays success or error message

**References**:
- Spec: US3 acceptance scenarios
- Plan: "Output Formatting"

**Acceptance Criteria**:
- [ ] Prompts "Enter task ID: "
- [ ] Prompts "Enter new title: "
- [ ] Success: "Task {id} updated successfully"
- [ ] TaskNotFoundError shows "Task not found with ID: {id}"
- [ ] ValidationError shows validation message

---

### T023 - Implement CLI Delete Task Handler

**ID**: T023
**Story**: US4
**Parallel**: No (depends on T019)

**Description**: Implement menu option 4 - Delete Task in `TodoCLI`.

**Preconditions**: T019 complete

**Expected Output**: Method `_handle_delete_task()`:
- Prompts for task ID
- Calls service.delete_task()
- Displays success or error message

**References**:
- Spec: US4 acceptance scenarios
- Plan: "Output Formatting"

**Acceptance Criteria**:
- [ ] Prompts "Enter task ID: "
- [ ] Success: "Task {id} deleted successfully"
- [ ] TaskNotFoundError shows "Task not found with ID: {id}"

---

### T024 - Implement CLI Mark Complete/Incomplete Handlers

**ID**: T024
**Story**: US5/US6
**Parallel**: No (depends on T019)

**Description**: Implement menu options 5 and 6 in `TodoCLI`.

**Preconditions**: T019 complete

**Expected Output**: Methods:
- `_handle_mark_complete()` - option 5
- `_handle_mark_incomplete()` - option 6
- Both prompt for ID, call service, display result

**References**:
- Spec: US5/US6 acceptance scenarios
- Plan: "Output Formatting" - Success/Informational Messages

**Acceptance Criteria**:
- [ ] Mark complete shows "Task {id} marked as complete"
- [ ] Already complete shows "Task {id} is already complete"
- [ ] Mark incomplete shows "Task {id} marked as incomplete"
- [ ] Already incomplete shows "Task {id} is already incomplete"
- [ ] TaskNotFoundError handled for both

---

### T025 - Implement CLI Main Loop and Exit

**ID**: T025
**Story**: US7
**Parallel**: No (depends on T024)

**Description**: Implement the main application loop and exit handling in `TodoCLI`.

**Preconditions**: T024 complete (all handlers implemented)

**Expected Output**: Methods:
- `run()` - main loop calling menu and handlers
- `_handle_exit()` - option 7, displays goodbye and exits
- Ctrl+C handling for graceful exit

**References**:
- Spec: US7 acceptance scenarios
- Plan: "Ctrl+C Handling" code example

**Acceptance Criteria**:
- [ ] Loop displays menu after each operation
- [ ] Option 7 shows warning about data loss
- [ ] Option 7 shows "Goodbye!" and exits
- [ ] Ctrl+C shows "\n\nGoodbye!" and exits cleanly
- [ ] No stack traces shown to user on interrupt

---

### T026 - Implement main.py Entry Point

**ID**: T026
**Story**: US7
**Parallel**: No (depends on T025)

**Description**: Complete `main.py` as the application entry point.

**Preconditions**: T025 complete

**Expected Output**: `main.py` containing:
- Imports for CLI, Service, Repository
- `main()` function wiring dependencies
- `if __name__ == "__main__"` block

**References**:
- Plan: "Entry Point (main.py)" section

**Acceptance Criteria**:
- [ ] `python main.py` starts the application
- [ ] Menu displays correctly
- [ ] All 7 options functional

---

## Phase 9: Integration Testing

**Purpose**: End-to-end validation of CLI flows

---

### T027 - Write Integration Tests for CLI

**ID**: T027
**Story**: ALL
**Parallel**: No (depends on T026)

**Description**: Create `tests/integration/test_cli.py` with end-to-end flow tests.

**Preconditions**: T026 complete (full application working)

**Expected Output**: `tests/integration/test_cli.py` with tests:
- Add task flow (input → confirmation)
- View tasks flow (empty and populated)
- Full CRUD cycle (add → view → update → complete → delete)
- Error scenarios (invalid ID, empty title)

**References**:
- Spec: All user stories
- Plan: "Integration Tests" table

**Acceptance Criteria**:
- [ ] Tests use mocked stdin/stdout
- [ ] Cover happy path for all features
- [ ] Cover key error paths
- [ ] All tests pass with `pytest tests/integration/`

---

## Phase 10: Polish & Validation

**Purpose**: Final cleanup and verification

---

### T028 - Verify All Acceptance Criteria

**ID**: T028
**Story**: ALL
**Parallel**: No

**Description**: Manual verification of all spec acceptance criteria.

**Preconditions**: T027 complete

**Expected Output**: Checklist verification:
- All 7 user stories pass acceptance scenarios
- All edge cases handled per spec
- All error messages match spec

**References**:
- Spec: All acceptance scenarios

**Acceptance Criteria**:
- [ ] US1: 3 scenarios pass
- [ ] US2: 3 scenarios pass
- [ ] US3: 4 scenarios pass
- [ ] US4: 3 scenarios pass
- [ ] US5: 3 scenarios pass
- [ ] US6: 3 scenarios pass
- [ ] US7: 2 scenarios pass

---

### T029 - Run Full Test Suite with Coverage

**ID**: T029
**Story**: ALL
**Parallel**: No (depends on T028)

**Description**: Execute complete test suite and verify coverage meets 80% threshold.

**Preconditions**: T028 complete

**Expected Output**:
- All tests pass
- Coverage report showing ≥80%
- No warnings or errors

**References**:
- Spec: NFR - Testing requirements
- Plan: "Test Commands" section

**Acceptance Criteria**:
- [ ] `pytest --cov=src/todo --cov-report=term-missing` passes
- [ ] Coverage ≥80% for all modules
- [ ] No test failures

---

### T030 - Final Constitution Compliance Check

**ID**: T030
**Story**: ALL
**Parallel**: No (depends on T029)

**Description**: Verify implementation complies with all constitution requirements.

**Preconditions**: T029 complete

**Expected Output**: Compliance verification:
- No databases used
- No file I/O for persistence
- No authentication
- No web/API concepts
- No features beyond spec
- Clean architecture maintained

**References**:
- Constitution: All sections
- Spec: Constraints section

**Acceptance Criteria**:
- [ ] Zero external runtime dependencies
- [ ] No imports of database/web/auth libraries
- [ ] All code fits within defined layers
- [ ] No TODO/FIXME comments referencing future phases

---

## Dependencies & Execution Order

### Dependency Graph

```
T001 (Setup)
  │
  ├─► T002 (pyproject.toml)
  │
  ├─► T003 (Task model) ─────────────┐
  │                                  │
  ├─► T004 (Exceptions) ◄────────────┤
  │                                  │
  └─► T005 (Repository) ◄────────────┘
        │
        ├─► T006 (Test models) [P]
        │
        ├─► T007 (Test repository) [P]
        │
        └─► T008 (Service.add_task)
              │
              └─► T009 (Test add_task)
                    │
                    └─► T010 (Service.get_all)
                          │
                          └─► T011 (Test get_all)
                                │
                                └─► T012 (Service.get/update)
                                      │
                                      └─► T013 (Test update)
                                            │
                                            └─► T014 (Service.delete)
                                                  │
                                                  └─► T015 (Test delete)
                                                        │
                                                        └─► T016 (Service.mark)
                                                              │
                                                              └─► T017 (Test mark)
                                                                    │
                                                                    └─► T018-T026 (CLI)
                                                                          │
                                                                          └─► T027-T030 (Integration & Polish)
```

### Parallel Opportunities

| Phase | Parallel Tasks |
|-------|----------------|
| Phase 2 | T003 + T004 can run in parallel |
| Phase 2 | T006 + T007 can run in parallel |

### Checkpoints

| After Task | Checkpoint |
|------------|------------|
| T007 | Foundation complete - service work can begin |
| T017 | All service methods complete - CLI work can begin |
| T026 | Full application functional - integration testing can begin |
| T030 | Phase 1 complete - ready for approval |

---

## Task Summary

| Phase | Tasks | Description |
|-------|-------|-------------|
| Setup | T001-T002 | Project structure |
| Foundational | T003-T007 | Domain model, repository, tests |
| US1 Add | T008-T009 | Service method, tests |
| US2 View | T010-T011 | Service method, tests |
| US3 Update | T012-T013 | Service methods, tests |
| US4 Delete | T014-T015 | Service method, tests |
| US5/6 Complete | T016-T017 | Service methods, tests |
| CLI | T018-T026 | Menu, handlers, main loop |
| Integration | T027 | End-to-end tests |
| Polish | T028-T030 | Verification, coverage, compliance |

**Total Tasks**: 30
**Estimated Parallel Opportunities**: 4 task pairs

---

**Tasks Version**: 1.0.0
**Author**: Agent
**Requires Approval**: Yes - Implementation cannot begin without explicit approval
