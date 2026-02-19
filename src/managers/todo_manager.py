"""
TodoManager class to handle all business logic for todo operations.
"""

import os
import sys
from typing import List, Optional

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.models.todo import Todo


class TodoManager:
    """
    Handles all business logic for todo operations.

    Responsibilities:
    - Manage collection of todos
    - Add new todos
    - Retrieve todos
    - Update existing todos
    - Delete todos
    - Mark todos as complete/incomplete
    """

    def __init__(self):
        """Initialize the TodoManager with an empty list of todos."""
        self.todos: List[Todo] = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Todo:
        """
        Add a new task to the todo list.

        Args:
            title: The title of the task
            description: The description of the task (optional)

        Returns:
            The newly created Todo object
        """
        if not title.strip():
            raise ValueError("Title cannot be empty or only whitespace")

        if len(title) > 500:
            raise ValueError("Title must be less than 500 characters")

        if len(description) > 2000:
            raise ValueError("Description must be less than 2000 characters")

        new_todo = Todo(
            id=self._next_id,
            title=title.strip(),
            description=description.strip(),
            completed=False
        )

        self.todos.append(new_todo)
        self._next_id += 1

        return new_todo

    def get_all_tasks(self) -> List[Todo]:
        """
        Get all tasks in the todo list.

        Returns:
            A list of all Todo objects
        """
        return self.todos.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Todo]:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == task_id:
                return todo
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task.

        Args:
            task_id: The ID of the task to update
            title: The new title (optional)
            description: The new description (optional)

        Returns:
            True if the task was updated, False if the task was not found
        """
        todo = self.get_task_by_id(task_id)
        if not todo:
            return False

        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty or only whitespace")
            if len(title) > 500:
                raise ValueError("Title must be less than 500 characters")
            todo.title = title.strip()

        if description is not None:
            if len(description) > 2000:
                raise ValueError("Description must be less than 2000 characters")
            todo.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if the task was not found
        """
        todo = self.get_task_by_id(task_id)
        if not todo:
            return False

        self.todos.remove(todo)
        return True

    def mark_complete(self, task_id: int, completed: bool = True) -> bool:
        """
        Mark a task as complete or incomplete.

        Args:
            task_id: The ID of the task to update
            completed: Whether the task should be marked as complete (default True)

        Returns:
            True if the task was updated, False if the task was not found
        """
        todo = self.get_task_by_id(task_id)
        if not todo:
            return False

        todo.completed = completed
        return True

    def toggle_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the task was toggled, False if the task was not found
        """
        todo = self.get_task_by_id(task_id)
        if not todo:
            return False

        todo.completed = not todo.completed
        return True