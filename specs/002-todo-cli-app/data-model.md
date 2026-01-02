# Data Model: Todo In-Memory Console Application

**Feature Branch**: `002-todo-cli-app`
**Date**: 2026-01-02

## Entity: Task

Represents a single todo item managed by the application.

### Fields

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | int | Yes | Auto-assigned | Unique positive integer identifier |
| `title` | str | Yes | N/A | Non-empty string (1-200 characters) |
| `description` | str | No | "" | Optional description text |
| `completed` | bool | No | False | Completion status flag |

### Validation Rules

1. **ID**:
   - Must be a positive integer (>= 1)
   - Must be unique across all tasks
   - Auto-incremented starting from 1
   - Never reused after task deletion

2. **Title**:
   - Required (non-empty after stripping whitespace)
   - Maximum 200 characters
   - Leading/trailing whitespace stripped

3. **Description**:
   - Optional
   - Maximum 1000 characters
   - Stored as empty string if not provided

4. **Completed**:
   - Boolean value (True/False)
   - Defaults to False for new tasks

### State Transitions

```
Incomplete (default) <---> Complete
```

### Constraints (Phase-01)

- All tasks stored in a single Python list
- No persistence beyond application runtime
- Maximum tasks: System memory limited (practical limit ~100,000)
- No sorting required (maintain insertion order)

### Data Flow

```
Add Task --> Generate ID --> Create Task Object --> Append to List
View Tasks --> Iterate List --> Format Output --> Display
Update Task --> Find by ID --> Modify Fields --> Update in List
Delete Task --> Find by ID --> Remove from List --> Free Memory
Toggle Status --> Find by ID --> Flip Boolean --> Update in List
```
