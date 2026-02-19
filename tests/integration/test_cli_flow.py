"""
Integration test for the CLI flow.
"""

import unittest
import io
import sys
from unittest.mock import patch, MagicMock
from src.managers.todo_manager import TodoManager
from src.cli.main import (
    display_menu, get_user_input, get_task_id, add_task, view_tasks,
    update_task, delete_task, mark_complete_toggle, main
)


class TestCLIIntegration(unittest.TestCase):
    """Integration tests for the CLI application flow."""

    def setUp(self):
        """Set up a fresh TodoManager instance for each test."""
        self.manager = TodoManager()

    @patch('builtins.input', side_effect=['Test Task Title', 'Test Description'])
    def test_add_task_integration(self, mock_input):
        """Test the full flow of adding a task."""
        # Verify no tasks exist initially
        self.assertEqual(len(self.manager.get_all_tasks()), 0)

        # Call the add_task function
        add_task(self.manager)

        # Verify the task was added
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Task Title")
        self.assertEqual(tasks[0].description, "Test Description")
        self.assertFalse(tasks[0].completed)

    @patch('builtins.input', side_effect=['Test Task', ''])  # Empty description
    def test_add_task_without_description_integration(self, mock_input):
        """Test adding a task without providing a description."""
        add_task(self.manager)

        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Task")
        self.assertEqual(tasks[0].description, "")
        self.assertFalse(tasks[0].completed)

    @patch('builtins.input', side_effect=['1'])
    @patch('sys.stdout', new_callable=io.StringIO)
    def test_view_tasks_integration(self, mock_stdout, mock_input):
        """Test viewing tasks after adding them."""
        # Add a task first
        self.manager.add_task("Test Task", "Test Description")

        # Capture printed output when viewing tasks
        view_tasks(self.manager)
        output = mock_stdout.getvalue()

        # Verify the output contains expected information
        self.assertIn("[1] Test Task", output)
        self.assertIn("Test Description", output)
        self.assertIn("Status: (Pending)", output)

    @patch('builtins.input', side_effect=['1', 'Updated Title', 'Updated Description'])
    def test_update_task_integration(self, mock_input):
        """Test updating a task's details."""
        # Add a task first
        self.manager.add_task("Original Title", "Original Description")

        # Verify initial state
        initial_task = self.manager.get_task_by_id(1)
        self.assertEqual(initial_task.title, "Original Title")
        self.assertEqual(initial_task.description, "Original Description")

        # Update the task
        update_task(self.manager)

        # Verify updated state
        updated_task = self.manager.get_task_by_id(1)
        self.assertEqual(updated_task.title, "Updated Title")
        self.assertEqual(updated_task.description, "Updated Description")

    @patch('builtins.input', side_effect=['1', 'yes'])  # Confirm deletion
    def test_delete_task_integration(self, mock_input):
        """Test deleting a task."""
        # Add tasks first
        self.manager.add_task("Task 1", "Description 1")
        self.manager.add_task("Task 2", "Description 2")

        # Verify we have 2 tasks initially
        self.assertEqual(len(self.manager.get_all_tasks()), 2)

        # Delete the first task
        delete_task(self.manager)

        # Verify only one task remains
        remaining_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(remaining_tasks), 1)
        self.assertEqual(remaining_tasks[0].id, 2)  # Second task should remain

    @patch('builtins.input', side_effect=['1'])
    def test_mark_complete_integration(self, mock_input):
        """Test marking a task as complete."""
        # Add a task first
        self.manager.add_task("Test Task", "Test Description")

        # Verify initial state (incomplete)
        initial_task = self.manager.get_task_by_id(1)
        self.assertFalse(initial_task.completed)

        # Mark as complete
        mark_complete_toggle(self.manager)

        # Verify updated state (complete)
        updated_task = self.manager.get_task_by_id(1)
        self.assertTrue(updated_task.completed)

    @patch('builtins.input', side_effect=['1'])
    def test_mark_incomplete_integration(self, mock_input):
        """Test marking a completed task as incomplete."""
        # Add and complete a task first
        self.manager.add_task("Test Task", "Test Description")
        self.manager.mark_complete(1, True)  # Mark as complete

        # Verify initial state (complete)
        initial_task = self.manager.get_task_by_id(1)
        self.assertTrue(initial_task.completed)

        # Mark as incomplete
        mark_complete_toggle(self.manager)

        # Verify updated state (incomplete)
        updated_task = self.manager.get_task_by_id(1)
        self.assertFalse(updated_task.completed)

    def test_todo_manager_full_workflow(self):
        """Test a complete workflow of operations through the TodoManager."""
        # Add multiple tasks
        task1 = self.manager.add_task("Task 1", "Description for task 1")
        task2 = self.manager.add_task("Task 2", "Description for task 2")
        task3 = self.manager.add_task("Task 3", "Description for task 3")

        # Verify all tasks were added
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 3)
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

        # Update the second task
        success = self.manager.update_task(2, title="Updated Task 2", description="Updated description")
        self.assertTrue(success)

        updated_task2 = self.manager.get_task_by_id(2)
        self.assertEqual(updated_task2.title, "Updated Task 2")
        self.assertEqual(updated_task2.description, "Updated description")

        # Mark the first task as complete
        success = self.manager.mark_complete(1, True)
        self.assertTrue(success)

        completed_task = self.manager.get_task_by_id(1)
        self.assertTrue(completed_task.completed)

        # Delete the third task
        success = self.manager.delete_task(3)
        self.assertTrue(success)

        # Verify final state: 2 tasks remain, with correct IDs and statuses
        final_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(final_tasks), 2)

        # Check that the remaining tasks are the correct ones
        task_ids = {task.id for task in final_tasks}
        self.assertEqual(task_ids, {1, 2})  # Task 3 was deleted

        # Verify task 1 is complete and task 2 is pending
        task1_final = self.manager.get_task_by_id(1)
        task2_final = self.manager.get_task_by_id(2)
        self.assertTrue(task1_final.completed)
        self.assertFalse(task2_final.completed)


if __name__ == '__main__':
    unittest.main()