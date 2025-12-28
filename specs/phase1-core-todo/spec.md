# Feature Specification: Phase 1 - Core Todo Console Application

**Feature Branch**: `phase1-core-todo`
**Created**: 2025-12-27
**Status**: Draft
**Constitution Compliance**: v1.0.0

---

## Overview

Phase 1 delivers an in-memory Python console application for single-user task management. This is a foundational phase with strictly limited scope - no persistence, no networking, no authentication.

### Scope Boundaries

| In Scope | Out of Scope |
|----------|--------------|
| In-memory task storage | Database persistence |
| Single user operation | Multi-user support |
| Console/CLI interface | Web/API interfaces |
| Basic CRUD operations | Advanced filtering/search |
| Menu-driven interaction | Command-line arguments |
| Runtime-only data | File-based storage |
| Basic task fields | Tags, categories, priorities |

---

## Task Data Model

### Entity: Task

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | Integer | Unique, auto-generated, positive | Unique identifier for the task |
| `title` | String | Required, 1-200 characters, non-empty after trim | The task description |
| `completed` | Boolean | Default: False | Completion status |
| `created_at` | DateTime | Auto-generated, immutable | Timestamp when task was created |

### Constraints

- **ID Generation**: Sequential integers starting from 1
- **Title Validation**: Must contain at least 1 non-whitespace character
- **Title Length**: Maximum 200 characters
- **Uniqueness**: IDs must be unique; titles may be duplicated

---

## User Scenarios & Testing

### User Story 1 - Add a New Task (Priority: P1)

As a user, I want to add a new task to my list so that I can track things I need to do.

**Why this priority**: Core functionality - without adding tasks, no other features work.

**Independent Test**: Can be fully tested by adding a task and receiving confirmation. Delivers the fundamental value of task capture.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** user selects "Add Task" and enters "Buy groceries", **Then** the task is created with a unique ID and confirmation is displayed showing the task ID and title.

2. **Given** the application is running, **When** user selects "Add Task" and enters an empty string or whitespace-only, **Then** an error message is displayed and no task is created.

3. **Given** the application is running, **When** user selects "Add Task" and enters a title exceeding 200 characters, **Then** an error message is displayed indicating the maximum length constraint.

---

### User Story 2 - View All Tasks (Priority: P1)

As a user, I want to view all my tasks so that I can see what I need to do.

**Why this priority**: Essential for user to see their data and verify other operations worked.

**Independent Test**: Can be tested by viewing the task list (empty or populated). Delivers visibility into tracked tasks.

**Acceptance Scenarios**:

1. **Given** tasks exist in the system, **When** user selects "View Tasks", **Then** all tasks are displayed showing ID, title, and completion status in a formatted list.

2. **Given** no tasks exist in the system, **When** user selects "View Tasks", **Then** a message is displayed indicating "No tasks found" or similar.

3. **Given** multiple tasks exist with mixed completion status, **When** user selects "View Tasks", **Then** all tasks are displayed with clear visual distinction between completed and incomplete tasks (e.g., `[X]` vs `[ ]`).

**Display Format**:
```
ID  | Status | Title                | Created
----|--------|----------------------|-----------------
1   | [ ]    | Buy groceries        | 2025-12-27 10:30
2   | [X]    | Call dentist         | 2025-12-27 09:15
```

---

### User Story 3 - Update Task Title (Priority: P2)

As a user, I want to update a task's title so that I can correct mistakes or add details.

**Why this priority**: Important for data accuracy but requires existing tasks (depends on P1).

**Independent Test**: Can be tested by updating an existing task's title and viewing the change.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists, **When** user selects "Update Task", enters ID 1, and provides new title "Buy groceries and milk", **Then** the task title is updated and confirmation is displayed.

2. **Given** no task with ID 99 exists, **When** user selects "Update Task" and enters ID 99, **Then** an error message is displayed: "Task not found with ID: 99".

3. **Given** a task exists, **When** user selects "Update Task" and provides an empty or whitespace-only new title, **Then** an error message is displayed and the task is not modified.

4. **Given** a task exists, **When** user selects "Update Task" and provides a title exceeding 200 characters, **Then** an error message is displayed indicating the maximum length constraint.

---

### User Story 4 - Delete Task (Priority: P2)

As a user, I want to delete a task so that I can remove tasks I no longer need.

**Why this priority**: Important for list management but requires existing tasks (depends on P1).

**Independent Test**: Can be tested by deleting an existing task and confirming it no longer appears in the list.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists, **When** user selects "Delete Task" and enters ID 1, **Then** the task is removed and confirmation is displayed: "Task 1 deleted successfully".

2. **Given** no task with ID 99 exists, **When** user selects "Delete Task" and enters ID 99, **Then** an error message is displayed: "Task not found with ID: 99".

3. **Given** a task is deleted, **When** user views the task list, **Then** the deleted task no longer appears.

---

### User Story 5 - Mark Task Complete (Priority: P2)

As a user, I want to mark a task as complete so that I can track my progress.

**Why this priority**: Core to task management workflow but requires existing tasks (depends on P1).

**Independent Test**: Can be tested by marking a task complete and verifying the status change in the task list.

**Acceptance Scenarios**:

1. **Given** an incomplete task with ID 1 exists, **When** user selects "Mark Complete" and enters ID 1, **Then** the task status changes to complete and confirmation is displayed.

2. **Given** a task with ID 1 is already complete, **When** user selects "Mark Complete" and enters ID 1, **Then** a message indicates the task is already complete (no error, informational only).

3. **Given** no task with ID 99 exists, **When** user selects "Mark Complete" and enters ID 99, **Then** an error message is displayed: "Task not found with ID: 99".

---

### User Story 6 - Mark Task Incomplete (Priority: P2)

As a user, I want to mark a task as incomplete so that I can reopen tasks if needed.

**Why this priority**: Allows correction of accidental completions, important for usability.

**Independent Test**: Can be tested by marking a completed task as incomplete and verifying the status change.

**Acceptance Scenarios**:

1. **Given** a complete task with ID 1 exists, **When** user selects "Mark Incomplete" and enters ID 1, **Then** the task status changes to incomplete and confirmation is displayed.

2. **Given** a task with ID 1 is already incomplete, **When** user selects "Mark Incomplete" and enters ID 1, **Then** a message indicates the task is already incomplete (no error, informational only).

3. **Given** no task with ID 99 exists, **When** user selects "Mark Incomplete" and enters ID 99, **Then** an error message is displayed: "Task not found with ID: 99".

---

### User Story 7 - Exit Application (Priority: P1)

As a user, I want to exit the application gracefully so that I can end my session.

**Why this priority**: Essential for basic usability - user must be able to quit.

**Independent Test**: Can be tested by selecting exit and confirming the application terminates cleanly.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** user selects "Exit", **Then** the application displays a goodbye message and terminates cleanly.

2. **Given** tasks exist in the system, **When** user selects "Exit", **Then** a warning is displayed that all data will be lost, and application terminates (no confirmation prompt required in Phase 1).

---

## CLI Interaction Flow

### Main Menu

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

Enter your choice (1-7): _
```

### Interaction Rules

1. **Menu Display**: Main menu is displayed after every operation completes
2. **Input Validation**: All menu choices must be validated (1-7 only)
3. **Invalid Choice**: Display "Invalid choice. Please enter a number between 1 and 7."
4. **Non-numeric Input**: Display "Invalid input. Please enter a number."
5. **Case Sensitivity**: Not applicable (numeric menu)

### Flow Diagrams

**Add Task Flow**:
```
[Main Menu] → Select 1 → "Enter task title: " → [Validate] → Success/Error → [Main Menu]
```

**View Tasks Flow**:
```
[Main Menu] → Select 2 → [Display Tasks or "No tasks found"] → [Main Menu]
```

**Update Task Flow**:
```
[Main Menu] → Select 3 → "Enter task ID: " → [Validate ID] →
  If not found: Error → [Main Menu]
  If found: "Enter new title: " → [Validate Title] → Success/Error → [Main Menu]
```

**Delete Task Flow**:
```
[Main Menu] → Select 4 → "Enter task ID: " → [Validate ID] →
  If not found: Error → [Main Menu]
  If found: Delete → Confirmation → [Main Menu]
```

**Mark Complete/Incomplete Flow**:
```
[Main Menu] → Select 5 or 6 → "Enter task ID: " → [Validate ID] →
  If not found: Error → [Main Menu]
  If found: Update status → Confirmation → [Main Menu]
```

---

## Edge Cases

### Input Validation

| Scenario | Expected Behavior |
|----------|-------------------|
| Empty task title | Error: "Task title cannot be empty" |
| Whitespace-only title | Error: "Task title cannot be empty" |
| Title > 200 characters | Error: "Task title cannot exceed 200 characters" |
| Non-numeric ID input | Error: "Invalid input. Please enter a number." |
| Negative ID | Error: "Task not found with ID: -1" |
| Zero ID | Error: "Task not found with ID: 0" |
| Non-existent ID | Error: "Task not found with ID: {id}" |

### State-Based Edge Cases

| Scenario | Expected Behavior |
|----------|-------------------|
| View empty task list | Message: "No tasks found." |
| Update on empty list | Prompt for ID, then error on any ID entered |
| Delete on empty list | Prompt for ID, then error on any ID entered |
| Mark complete on already complete task | Informational message, no error |
| Mark incomplete on already incomplete task | Informational message, no error |

### ID Management

| Scenario | Expected Behavior |
|----------|-------------------|
| First task created | ID = 1 |
| Second task created | ID = 2 |
| Task 1 deleted, new task created | ID = 3 (IDs are never reused) |

---

## Requirements

### Functional Requirements

- **FR-001**: System MUST allow users to add a new task with a title
- **FR-002**: System MUST auto-generate unique sequential IDs for tasks
- **FR-003**: System MUST validate task titles (non-empty, max 200 chars)
- **FR-004**: System MUST display all tasks with ID, status, title, and created timestamp
- **FR-005**: System MUST allow users to update task titles by ID
- **FR-006**: System MUST allow users to delete tasks by ID
- **FR-007**: System MUST allow users to mark tasks as complete by ID
- **FR-008**: System MUST allow users to mark tasks as incomplete by ID
- **FR-009**: System MUST display appropriate error messages for invalid operations
- **FR-010**: System MUST provide a menu-driven interface with numbered options
- **FR-011**: System MUST return to the main menu after each operation
- **FR-012**: System MUST allow graceful exit with a goodbye message
- **FR-013**: System MUST store tasks in memory only (no persistence)

### Non-Functional Requirements

- **NFR-001**: Application MUST be a single Python file or module
- **NFR-002**: Application MUST run without external dependencies beyond Python standard library
- **NFR-003**: Application MUST use Python 3.11 or higher
- **NFR-004**: Application MUST handle keyboard interrupt (Ctrl+C) gracefully
- **NFR-005**: All user-facing messages MUST be clear and actionable

---

## Success Criteria

### Measurable Outcomes

- **SC-001**: User can complete the full CRUD cycle (add, view, update, delete) in under 60 seconds
- **SC-002**: All 13 functional requirements pass acceptance testing
- **SC-003**: All edge cases in the specification are handled without crashes
- **SC-004**: Application runs without any external package installation
- **SC-005**: 100% of error scenarios display user-friendly messages (no stack traces to user)

### Definition of Done

- [ ] All user stories implemented with acceptance criteria passing
- [ ] All edge cases handled per specification
- [ ] Unit tests cover all business logic (≥80% coverage)
- [ ] Code follows clean architecture principles from constitution
- [ ] No references to future phase features in code or comments
- [ ] Application runs via `python main.py` (or similar single entry point)

---

## Constraints (from Constitution)

This specification complies with the Evolution of Todo Constitution v1.0.0:

- **No databases** - All storage is in-memory Python data structures
- **No files** - No file I/O for persistence
- **No authentication** - Single user, no login/security
- **No web or API concepts** - Pure console application
- **No advanced features** - Basic CRUD only as specified
- **No future phase references** - Self-contained Phase 1 scope

---

## Glossary

| Term | Definition |
|------|------------|
| Task | A single todo item with ID, title, status, and timestamp |
| CRUD | Create, Read, Update, Delete operations |
| CLI | Command Line Interface |
| In-memory | Data stored in RAM, lost when application exits |

---

**Specification Version**: 1.0.0
**Author**: Agent
**Requires Approval**: Yes - Plan phase cannot begin without explicit approval
