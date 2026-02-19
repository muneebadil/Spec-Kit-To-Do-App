"""
Todo class representing a single todo item.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """
    Represents a single todo item in the user's task list.

    Attributes:
        id: Unique identifier for the task
        title: Short descriptive title of the task
        description: Detailed description of the task
        completed: Completion status of the task
    """

    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __str__(self) -> str:
        """Return a string representation of the todo item."""
        status = "Complete" if self.completed else "Pending"
        return f"[{self.id}] {self.title}\n    {self.description or 'No description'}\n    Status: {status}"

    def __repr__(self) -> str:
        """Return a detailed string representation of the todo item."""
        return f"Todo(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"