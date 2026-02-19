# Quickstart Guide: Todo CLI Application

**Feature**: Todo CLI Application
**Date**: 2026-02-19

## Getting Started

The Todo CLI Application is a command-line tool for managing your personal tasks. This guide will help you set up and start using the application.

## Prerequisites

- Python 3.13 or higher
- UV package manager (optional, for dependency management)

## Installation

Since this is a pure Python application with no external dependencies, no installation is required beyond having Python 3.13+ installed.

To run the application:
```bash
python src/cli/main.py
```

## Running the Application

1. Navigate to the project root directory
2. Execute the main application file:
   ```bash
   python src/cli/main.py
   ```

3. The application will start and display a menu with available options

## Basic Usage

Once the application starts, you'll see a menu with the following options:

### 1. Add Task
- Select option 1 to add a new task
- Enter the task title when prompted
- Optionally enter a task description
- The system will assign a unique ID and mark it as pending

### 2. View Tasks
- Select option 2 to see all tasks
- The system displays all tasks with ID, title, description, and status

### 3. Update Task
- Select option 3 to update an existing task
- Enter the task ID you want to update
- Enter the new title (or press Enter to keep current)
- Enter the new description (or press Enter to keep current)

### 4. Delete Task
- Select option 4 to delete a task
- Enter the task ID you want to delete
- Confirm the deletion

### 5. Mark Complete/Incomplete
- Select option 5 to toggle task status
- Enter the task ID you want to update
- The system will toggle the completion status

### 6. Exit
- Select option 6 to quit the application
- Note: All data will be lost when the application exits (in-memory storage)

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
Enter task description (optional): Get milk, bread, and eggs
Task added successfully with ID: 1

Choose an option: 2
All Tasks:
[1] Buy groceries - Get milk, bread, and eggs (Pending)

Choose an option: 5
Enter task ID to mark complete/incomplete: 1
Task 1 marked as complete

Choose an option: 2
All Tasks:
[1] Buy groceries - Get milk, bread, and eggs (Complete)

Choose an option: 6
Goodbye!
```

## Troubleshooting

### Common Issues

**Issue**: "Command not found" when running python command
**Solution**: Ensure Python 3.13+ is installed and in your PATH

**Issue**: Application crashes with error
**Solution**: Check that you're entering valid inputs (numbers for IDs, text for titles)

**Issue**: Task ID not found
**Solution**: Use option 2 to view all tasks and their IDs before performing operations

## Development Setup

For developers wanting to contribute to the application:

1. Clone the repository
2. Ensure Python 3.13+ is installed
3. Run the application directly with `python src/cli/main.py`
4. Run tests with `python -m unittest discover tests/`

## Testing

Run all tests:
```bash
python -m unittest discover tests/
```

Run specific test file:
```bash
python -m unittest tests.unit.test_todo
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