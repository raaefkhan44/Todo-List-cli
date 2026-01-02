# Quickstart: Todo In-Memory Console Application

**Feature Branch**: `002-todo-cli-app`
**Date**: 2026-01-02

## Prerequisites

- Python 3.13 or higher
- UV package manager (recommended)

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd phase-1_todo-cli_app

# Create virtual environment with UV
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies (none required for Phase-01)
uv pip install -e .
```

## Running the Application

```bash
# From the project root
python -m src.main

# Or if installed as a module
todo-cli
```

## User Guide

### Main Menu

When you start the application, you'll see:

```
=== Todo Application ===

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6):
```

### Adding a Task

1. Select option `1`
2. Enter title when prompted
3. Enter description (optional - press Enter to skip)

```
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread
Task created successfully! ID: 1
```

### Viewing Tasks

1. Select option `2`
2. All tasks display with ID, status, and details

```
=== Task List ===

ID | Status      | Title
-----------------------
1  | [Incomplete] Buy groceries
2  | [Complete]  Finish report

Total: 2 tasks
```

### Updating a Task

1. Select option `3`
2. Enter the task ID to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

```
Enter task ID to update: 1
Enter new title (leave blank to keep current): Buy groceries and supplies
Enter new description (leave blank to keep current):
Task 1 updated successfully!
```

### Deleting a Task

1. Select option `4`
2. Enter the task ID to delete

```
Enter task ID to delete: 1
Task 1 deleted successfully!
```

### Marking Complete/Incomplete

1. Select option `5`
2. Enter the task ID
3. Enter `c` for complete or `i` for incomplete

```
Enter task ID: 1
Mark as (c)omplete or (i)ncomplete: c
Task 1 marked as Complete!
```

### Exiting

Select option `6` to exit the application.

## Examples

### Typical Session

```
=== Todo Application ===

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6): 1
Enter task title: Learn Python
Enter task description (optional): Complete the official tutorial
Task created successfully! ID: 1

Enter your choice (1-6): 1
Enter task title: Build a todo app
Enter task description (optional):
Task created successfully! ID: 2

Enter your choice (1-6): 2
=== Task List ===

ID | Status      | Title
-----------------------
1  | [Incomplete] Learn Python
2  | [Incomplete] Build a todo app

Total: 2 tasks

Enter your choice (1-6): 5
Enter task ID: 1
Mark as (c)omplete or (i)ncomplete: c
Task 1 marked as Complete!

Enter your choice (1-6): 2
=== Task List ===

ID | Status      | Title
-----------------------
1  | [Complete]  Learn Python
2  | [Incomplete] Build a todo app

Total: 2 tasks

Enter your choice (1-6): 6
Goodbye! Thanks for using Todo App.
```

## Troubleshooting

**Application won't start**:
- Ensure Python 3.13+ is installed: `python --version`
- Check virtual environment is activated

**Task not found errors**:
- Use "View Tasks" to see all available IDs
- Remember IDs change after deletion

**Keyboard interrupt (Ctrl+C)**:
- Press Ctrl+C to gracefully exit the application
