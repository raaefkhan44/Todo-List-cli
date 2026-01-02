# Todo CLI Application

A simple, in-memory Python CLI application for managing daily tasks.

## Features

- Add tasks with title and optional description
- View all tasks with completion status
- Update task title and description
- Delete tasks by ID
- Mark tasks as complete or incomplete
- All data stored in memory (no persistence required)

## Requirements

- Python 3.13 or higher

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd phase-1_todo-cli_app

# Install the package
pip install -e .
```

## Usage

Run the application:

```bash
python -m src.main
# Or if installed as a package:
todo-cli
```

## Main Menu

```
1. Add Task      - Create a new task
2. View Tasks    - See all your tasks
3. Update Task   - Modify task details
4. Delete Task   - Remove a task
5. Mark Complete/Incomplete - Toggle task status
6. Exit          - Quit the application
```

## Example Session

```
=== Todo Application ===

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6): 1
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread
Task created successfully! ID: 1

Enter your choice (1-6): 1
Enter task title: Finish report
Enter task description (optional): Complete Q4 analysis
Task created successfully! ID: 2

Enter your choice (1-6): 2

--- Task List ---

ID | Status      | Title
--------------------------------------------------
1  | [Incomplete] | Buy groceries
2  | [Incomplete] | Finish report

Total: 2 tasks

Enter your choice (1-6): 5

--- Mark Complete/Incomplete ---

Enter task ID: 1
Mark as (c)omplete or (i)ncomplete: c
Task 1 marked as Complete!

Enter your choice (1-6): 6
Goodbye! Thanks for using Todo App.
```

## License

MIT
"# Todo-List-cli" 
