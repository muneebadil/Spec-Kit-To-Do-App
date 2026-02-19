#!/usr/bin/env python3
"""
Main CLI application for the Todo CLI Application.
"""

import sys
import os
from typing import Optional

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.managers.todo_manager import TodoManager


def display_menu():
    """Display the main menu options."""
    print("\nWelcome to the Todo CLI Application!\n")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")


def get_user_input(prompt: str) -> str:
    """Get input from the user with a prompt."""
    return input(prompt).strip()


def get_task_id() -> Optional[int]:
    """Get a valid task ID from the user."""
    try:
        task_id_input = get_user_input("Enter task ID: ").strip()
        if not task_id_input:
            print("Task ID cannot be empty.")
            return None
        task_id = int(task_id_input)
        if task_id <= 0:
            print("Task ID must be a positive number.")
            return None
        return task_id
    except ValueError:
        print("Invalid task ID. Please enter a number.")
        return None


def add_task(manager: TodoManager):
    """Handle adding a new task."""
    print("\n--- Add Task ---")
    title = get_user_input("Enter task title: ")

    if not title:
        print("Title cannot be empty.")
        return

    description = get_user_input("Enter task description (optional, press Enter to skip): ")

    try:
        task = manager.add_task(title, description)
        print(f"Task added successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error adding task: {e}")


def view_tasks(manager: TodoManager):
    """Handle viewing all tasks."""
    print("\n--- All Tasks ---")
    tasks = manager.get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    for task in tasks:
        status = "(Complete)" if task.completed else "(Pending)"
        print(f"[{task.id}] {task.title}")
        print(f"    {task.description or 'No description'}")
        print(f"    Status: {status}")
        print()


def update_task(manager: TodoManager):
    """Handle updating a task."""
    print("\n--- Update Task ---")
    task_id = get_task_id()
    if task_id is None:
        return

    # Check if task exists
    existing_task = manager.get_task_by_id(task_id)
    if not existing_task:
        print(f"Task with ID {task_id} does not exist.")
        return

    print(f"Updating task {task_id}: {existing_task.title}")

    # Get new title (or keep current if empty)
    new_title = get_user_input(f"Enter new title (current: '{existing_task.title}', press Enter to keep current): ")
    if new_title == "":
        new_title = None

    # Get new description (or keep current if empty)
    new_description = get_user_input(f"Enter new description (current: '{existing_task.description}', press Enter to keep current): ")
    if new_description == "":
        new_description = None

    try:
        success = manager.update_task(task_id, new_title, new_description)
        if success:
            print("Task updated successfully!")
        else:
            print("Failed to update task.")
    except ValueError as e:
        print(f"Error updating task: {e}")


def delete_task(manager: TodoManager):
    """Handle deleting a task."""
    print("\n--- Delete Task ---")
    task_id = get_task_id()
    if task_id is None:
        return

    # Confirm deletion
    existing_task = manager.get_task_by_id(task_id)
    if not existing_task:
        print(f"Task with ID {task_id} does not exist.")
        return

    print(f"Are you sure you want to delete task {task_id}: '{existing_task.title}'?")
    confirm = get_user_input("Type 'yes' to confirm deletion: ").lower()

    if confirm == 'yes':
        success = manager.delete_task(task_id)
        if success:
            print("Task deleted successfully!")
        else:
            print("Failed to delete task.")
    else:
        print("Deletion cancelled.")


def mark_complete_toggle(manager: TodoManager):
    """Handle marking a task as complete/incomplete."""
    print("\n--- Mark Complete/Incomplete ---")
    task_id = get_task_id()
    if task_id is None:
        return

    # Check if task exists
    existing_task = manager.get_task_by_id(task_id)
    if not existing_task:
        print(f"Task with ID {task_id} does not exist.")
        return

    current_status = "Complete" if existing_task.completed else "Pending"
    print(f"Current status of task {task_id} ('{existing_task.title}'): {current_status}")

    # Toggle the status
    success = manager.toggle_completion(task_id)
    if success:
        new_status = "Complete" if existing_task.completed else "Pending"
        print(f"Task {task_id} marked as {new_status}!")
    else:
        print("Failed to update task status.")


def main():
    """Main function to run the CLI application."""
    manager = TodoManager()

    print("Welcome to the Todo CLI Application!")

    while True:
        display_menu()

        choice = get_user_input("\nChoose an option (1-6): ").strip()

        if choice == '1':
            add_task(manager)
        elif choice == '2':
            view_tasks(manager)
        elif choice == '3':
            update_task(manager)
        elif choice == '4':
            delete_task(manager)
        elif choice == '5':
            mark_complete_toggle(manager)
        elif choice == '6':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

        # Pause to let user see the result before showing menu again
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()