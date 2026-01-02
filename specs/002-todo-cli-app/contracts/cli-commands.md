# CLI Command Contracts: Todo In-Memory Console Application

**Feature Branch**: `002-todo-cli-app`
**Date**: 2026-01-02

## Menu Options

The application presents an interactive menu with the following options:

### 1. Add Task

**Input**: User responds to interactive prompts
```
Enter task title: <string>
Enter task description (optional): <string or Enter>
```

**Output**: Success message with task ID
```
Task created successfully! ID: 1
```

**Error Cases**:
- Empty title: "Error: Task title cannot be empty."
- Title too long (>200 chars): "Error: Title must be 200 characters or less."

---

### 2. View Tasks

**Input**: No additional input required (menu selection only)

**Output**: Formatted task list
```
=== Task List ===

ID | Status      | Title
-----------------------
1  | [Incomplete] Buy groceries
2  | [Complete]  Finish report

Total: 2 tasks
```

**Empty State**:
```
=== Task List ===

No tasks yet. Add a task to get started!
```

---

### 3. Update Task

**Input**: Interactive prompts
```
Enter task ID to update: <number>
Enter new title (leave blank to keep current): <string or Enter>
Enter new description (leave blank to keep current): <string or Enter>
```

**Output**: Success message
```
Task 1 updated successfully!
```

**Error Cases**:
- Invalid ID format: "Error: Please enter a valid number."
- Task not found: "Error: Task 99 not found."

---

### 4. Delete Task

**Input**: Menu selection + confirmation
```
Enter task ID to delete: <number>
```

**Output**: Success message
```
Task 1 deleted successfully!
```

**Error Cases**:
- Invalid ID format: "Error: Please enter a valid number."
- Task not found: "Error: Task 99 not found."

---

### 5. Mark Complete / Incomplete

**Input**: Interactive prompts
```
Enter task ID: <number>
Mark as (c)omplete or (i)ncomplete: <c or i>
```

**Output**: Success message
```
Task 1 marked as Complete!
```

**Error Cases**:
- Invalid ID format: "Error: Please enter a valid number."
- Task not found: "Error: Task 99 not found."
- Invalid status choice: "Error: Please enter 'c' for complete or 'i' for incomplete."

---

### 6. Exit

**Input**: Menu selection only

**Output**: Goodbye message
```
Goodbye! Thanks for using Todo App.
```

---

## Global Commands

### Invalid Menu Selection

**Input**: Any number outside 1-6
```
Error: Please enter a number between 1 and 6.
```

### Keyboard Interrupt (Ctrl+C)

**Output**:
```
\nGoodbye! Thanks for using Todo App.
```
