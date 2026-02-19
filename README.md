# Todo CLI Application

A simple command-line interface application for managing your personal todo list. This application allows you to add, view, update, delete, and mark tasks as complete/incomplete - all from the comfort of your terminal.

## Features

- Add new tasks with titles and descriptions
- View all your tasks with their status
- Update existing task details
- Delete tasks you no longer need
- Mark tasks as complete or incomplete
- All data stored in-memory (data is lost when the application exits)

## Prerequisites

- Python 3.13 or higher

## Installation

Since this is a pure Python application with no external dependencies, no installation is required beyond having Python 3.13+ installed.

## Usage

To run the application:

```bash
python src/cli/main.py
```

The application will start and display a menu with available options:

1. **Add Task**: Create a new task with a title and optional description
2. **View Tasks**: See all your tasks with their ID, title, description, and status
3. **Update Task**: Modify the title or description of an existing task
4. **Delete Task**: Remove a task from your list
5. **Mark Complete/Incomplete**: Toggle the completion status of a task
6. **Exit**: Quit the application

## Example Workflow

```
Welcome to the Todo CLI Application!

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Choose an option: 1
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Get milk, bread, and eggs
Task added successfully with ID: 1

Choose an option: 2
--- All Tasks ---
[1] Buy groceries
    Get milk, bread, and eggs
    Status: (Pending)

Choose an option: 5
--- Mark Complete/Incomplete ---
Enter task ID: 1
Current status of task 1 ('Buy groceries'): Pending
Task 1 marked as Complete!

Choose an option: 2
--- All Tasks ---
[1] Buy groceries
    Get milk, bread, and eggs
    Status: (Complete)

Choose an option: 6
Goodbye!
```

## Project Structure

```
src/
├── models/
│   └── todo.py          # Task data model
├── managers/
│   └── todo_manager.py  # Business logic
└── cli/
    └── main.py          # CLI interface
tests/
├── unit/
│   ├── test_todo.py
│   └── test_todo_manager.py
└── integration/
    └── test_cli_flow.py
```

## Development

To run the application during development:

```bash
python src/cli/main.py
```

To run tests (if any exist):

```bash
python -m unittest discover tests/
```

## License

This project is licensed under the MIT License.