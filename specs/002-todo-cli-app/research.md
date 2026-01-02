# Research: Todo In-Memory Console Application

**Feature Branch**: `002-todo-cli-app`
**Date**: 2026-01-02
**Research Focus**: Phase-01 Technical Implementation Decisions

## Research Questions

### RQ1: Python CLI Framework Selection

**Decision**: Use Python's built-in `argparse` module with a menu-driven wrapper.

**Rationale**:
- No external dependencies required (constitution allows UV for env management, but prefer stdlib)
- `argparse` provides robust argument parsing, help generation, and error handling
- Menu-driven approach simplifies user interaction for non-technical users
- Industry standard for Python CLI tools

**Alternatives Considered**:
- `click`: More concise but requires learning decorator patterns
- `typer`: Modern but built on click, adds complexity
- `sys.argv` + manual parsing: Too error-prone, no built-in help

---

### RQ2: In-Memory Data Structure

**Decision**: Use Python `list` with auto-incrementing integer IDs.

**Rationale**:
- Simple and efficient for Phase-01 scale (<1000 tasks)
- O(n) operations acceptable given constraints
- Auto-incrementing IDs prevent collisions
- Clear, predictable behavior

**Alternatives Considered**:
- `dict` with ID keys: O(1) lookups but adds complexity
- `set`: Doesn't support duplicates but loses order
- Database: Forbidden by Phase-01 constraints

---

### RQ3: Task Object Structure

**Decision**: Use Python `dataclass` for Task entity.

**Rationale**:
- Type hints provide documentation
- Automatic `__init__`, `__repr__`, `__eq__`
- Clear field definitions
- Compatible with Python 3.10+ (Phase-01 uses 3.13+)

**Structure**:
```python
@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

---

### RQ4: CLI Interaction Pattern

**Decision**: Interactive menu-driven interface with numbered options.

**Rationale**:
- User-friendly for non-technical users
- Clear visual hierarchy
- Easy to extend with new options
- Consistent with terminal application conventions

**Menu Structure**:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

---

### RQ5: Error Handling Strategy

**Decision**: User-friendly error messages with specific guidance.

**Rationale**:
- Non-technical users need clear feedback
- Error messages should suggest next actions
- Avoid technical jargon in output

**Error Types**:
- Invalid input: "Please enter a number between 1 and 6"
- Task not found: "Task 99 not found. Use 'View Tasks' to see available IDs."
- Empty title: "Task title cannot be empty. Please enter a title."

---

## Technical Decisions Summary

| Category | Decision | Justification |
|----------|----------|---------------|
| CLI Framework | argparse + menu wrapper | Stdlib, no deps, user-friendly |
| Data Structure | list with auto-increment IDs | Simple, deterministic, Phase-01 appropriate |
| Task Entity | dataclass | Type safety, clear structure |
| Interaction | Numbered menu | Easy to use, extensible |
| Error Handling | User-friendly messages | Accessibility for non-technical users |

## Implementation Notes

- No external packages required (only Python stdlib)
- Source code in `src/` directory per constitution
- Single module structure for Phase-01 simplicity
- All state in-memory for application lifetime
