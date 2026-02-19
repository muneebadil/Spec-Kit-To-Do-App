"""
Unit tests for the TodoManager class.
"""

import unittest
from src.managers.todo_manager import TodoManager
from src.models.todo import Todo


class TestTodoManager(unittest.TestCase):
    """Test cases for the TodoManager class."""

    def setUp(self):
        """Set up a fresh TodoManager instance for each test."""
        self.manager = TodoManager()

    def test_initial_state(self):
        """Test that TodoManager starts with empty list and ID counter at 1."""
        self.assertEqual(len(self.manager.get_all_tasks()), 0)
        self.assertEqual(self.manager._next_id, 1)

    def test_add_task_basic(self):
        """Test adding a basic task."""
        task = self.manager.add_task("Test Title")

        self.assertEqual(len(self.manager.get_all_tasks()), 1)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)

    def test_add_task_with_description(self):
        """Test adding a task with description."""
        task = self.manager.add_task("Test Title", "Test Description")

        self.assertEqual(len(self.manager.get_all_tasks()), 1)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Test Description")
        self.assertFalse(task.completed)

    def test_add_multiple_tasks_ids(self):
        """Test that multiple tasks get sequential IDs."""
        task1 = self.manager.add_task("Task 1")
        task2 = self.manager.add_task("Task 2")
        task3 = self.manager.add_task("Task 3")

        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")

        tasks = self.manager.get_all_tasks()

        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Task 1")
        self.assertEqual(tasks[1].title, "Task 2")

    def test_get_task_by_id_found(self):
        """Test getting a task by ID when it exists."""
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        task3 = self.manager.add_task("Task 3")

        found_task = self.manager.get_task_by_id(3)

        self.assertEqual(found_task, task3)
        self.assertEqual(found_task.title, "Task 3")

    def test_get_task_by_id_not_found(self):
        """Test getting a task by ID when it doesn't exist."""
        self.manager.add_task("Task 1")

        found_task = self.manager.get_task_by_id(5)

        self.assertIsNone(found_task)

    def test_update_task_title(self):
        """Test updating a task's title."""
        self.manager.add_task("Original Title", "Original Description")

        result = self.manager.update_task(1, title="New Title")

        self.assertTrue(result)
        task = self.manager.get_task_by_id(1)
        self.assertEqual(task.title, "New Title")
        self.assertEqual(task.description, "Original Description")

    def test_update_task_description(self):
        """Test updating a task's description."""
        self.manager.add_task("Original Title", "Original Description")

        result = self.manager.update_task(1, description="New Description")

        self.assertTrue(result)
        task = self.manager.get_task_by_id(1)
        self.assertEqual(task.title, "Original Title")
        self.assertEqual(task.description, "New Description")

    def test_update_task_both_fields(self):
        """Test updating both title and description."""
        self.manager.add_task("Original Title", "Original Description")

        result = self.manager.update_task(1, title="New Title", description="New Description")

        self.assertTrue(result)
        task = self.manager.get_task_by_id(1)
        self.assertEqual(task.title, "New Title")
        self.assertEqual(task.description, "New Description")

    def test_update_nonexistent_task(self):
        """Test updating a task that doesn't exist."""
        result = self.manager.update_task(99, title="New Title")

        self.assertFalse(result)

    def test_delete_task_exists(self):
        """Test deleting a task that exists."""
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")

        result = self.manager.delete_task(1)

        self.assertTrue(result)
        self.assertEqual(len(self.manager.get_all_tasks()), 1)
        remaining_task = self.manager.get_all_tasks()[0]
        self.assertEqual(remaining_task.id, 2)

    def test_delete_nonexistent_task(self):
        """Test deleting a task that doesn't exist."""
        self.manager.add_task("Task 1")

        result = self.manager.delete_task(99)

        self.assertFalse(result)
        self.assertEqual(len(self.manager.get_all_tasks()), 1)

    def test_mark_complete(self):
        """Test marking a task as complete."""
        self.manager.add_task("Task 1")

        result = self.manager.mark_complete(1, True)

        self.assertTrue(result)
        task = self.manager.get_task_by_id(1)
        self.assertTrue(task.completed)

    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        self.manager.add_task("Task 1")
        self.manager.mark_complete(1, True)  # First mark as complete

        result = self.manager.mark_complete(1, False)

        self.assertTrue(result)
        task = self.manager.get_task_by_id(1)
        self.assertFalse(task.completed)

    def test_mark_complete_nonexistent_task(self):
        """Test marking a non-existent task."""
        result = self.manager.mark_complete(99, True)

        self.assertFalse(result)

    def test_toggle_completion(self):
        """Test toggling a task's completion status."""
        self.manager.add_task("Task 1")

        # Initially False, should become True
        result1 = self.manager.toggle_completion(1)
        task = self.manager.get_task_by_id(1)
        self.assertTrue(result1)
        self.assertTrue(task.completed)

        # Now True, should become False
        result2 = self.manager.toggle_completion(1)
        task = self.manager.get_task_by_id(1)
        self.assertTrue(result2)
        self.assertFalse(task.completed)

    def test_toggle_nonexistent_task(self):
        """Test toggling a non-existent task."""
        result = self.manager.toggle_completion(99)

        self.assertFalse(result)

    def test_empty_title_validation(self):
        """Test that adding a task with empty title raises ValueError."""
        with self.assertRaises(ValueError):
            self.manager.add_task("")

        with self.assertRaises(ValueError):
            self.manager.add_task("   ")  # Only whitespace

    def test_long_title_validation(self):
        """Test that adding a task with too long title raises ValueError."""
        long_title = "A" * 501  # More than 500 characters

        with self.assertRaises(ValueError):
            self.manager.add_task(long_title)

    def test_long_description_validation(self):
        """Test that adding a task with too long description raises ValueError."""
        long_description = "A" * 2001  # More than 2000 characters

        with self.assertRaises(ValueError):
            self.manager.add_task("Valid Title", long_description)

    def test_update_empty_title_validation(self):
        """Test that updating a task with empty title raises ValueError."""
        self.manager.add_task("Original Title")

        with self.assertRaises(ValueError):
            self.manager.update_task(1, title="")

        with self.assertRaises(ValueError):
            self.manager.update_task(1, title="   ")  # Only whitespace

    def test_update_long_title_validation(self):
        """Test that updating a task with too long title raises ValueError."""
        self.manager.add_task("Original Title")
        long_title = "A" * 501  # More than 500 characters

        with self.assertRaises(ValueError):
            self.manager.update_task(1, title=long_title)

    def test_update_long_description_validation(self):
        """Test that updating a task with too long description raises ValueError."""
        self.manager.add_task("Original Title")
        long_description = "A" * 2001  # More than 2000 characters

        with self.assertRaises(ValueError):
            self.manager.update_task(1, description=long_description)


if __name__ == '__main__':
    unittest.main()