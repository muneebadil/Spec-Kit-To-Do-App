"""
Unit tests for the Todo model.
"""

import unittest
from src.models.todo import Todo


class TestTodo(unittest.TestCase):
    """Test cases for the Todo class."""

    def test_todo_creation(self):
        """Test creating a Todo object with all attributes."""
        todo = Todo(id=1, title="Test Task", description="Test Description", completed=False)

        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test Task")
        self.assertEqual(todo.description, "Test Description")
        self.assertFalse(todo.completed)

    def test_todo_defaults(self):
        """Test creating a Todo object with default values."""
        todo = Todo(id=1, title="Test Task")

        self.assertEqual(todo.id, 1)
        self.assertEqual(todo.title, "Test Task")
        self.assertEqual(todo.description, "")
        self.assertFalse(todo.completed)

    def test_todo_str_representation(self):
        """Test the string representation of a Todo object."""
        todo = Todo(id=1, title="Test Task", description="Test Description", completed=False)
        expected_str = "[1] Test Task\n    Test Description\n    Status: Pending"

        self.assertEqual(str(todo), expected_str)

    def test_todo_completed_str_representation(self):
        """Test the string representation of a completed Todo object."""
        todo = Todo(id=1, title="Test Task", description="Test Description", completed=True)
        expected_str = "[1] Test Task\n    Test Description\n    Status: Complete"

        self.assertEqual(str(todo), expected_str)

    def test_todo_repr_representation(self):
        """Test the detailed string representation of a Todo object."""
        todo = Todo(id=1, title="Test Task", description="Test Description", completed=False)
        expected_repr = "Todo(id=1, title='Test Task', description='Test Description', completed=False)"

        self.assertEqual(repr(todo), expected_repr)

    def test_todo_equality(self):
        """Test equality comparison between Todo objects."""
        todo1 = Todo(id=1, title="Test Task", description="Test Description", completed=False)
        todo2 = Todo(id=1, title="Test Task", description="Test Description", completed=False)
        todo3 = Todo(id=2, title="Test Task", description="Test Description", completed=False)

        # Note: dataclass automatically implements equality
        self.assertEqual(todo1, todo2)
        self.assertNotEqual(todo1, todo3)


if __name__ == '__main__':
    unittest.main()