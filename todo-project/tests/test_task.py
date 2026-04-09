import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import unittest
from todo.task import Task

class TestTask(unittest.TestCase):
    def test_init_default_values(self):
        task = Task(1, "Test description")
        self.assertEqual(task.task_id, 1)
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.completed)
        self.assertEqual(task.priority, "normal")
        self.assertEqual(task.category, "general")

    def test_init_custom_values(self):
        task = Task(2, "Another description", True, "high", "work")
        self.assertEqual(task.task_id, 2)
        self.assertEqual(task.description, "Another description")
        self.assertTrue(task.completed)
        self.assertEqual(task.priority, "high")
        self.assertEqual(task.category, "work")

    def test_to_dict(self):
        task = Task(3, "Task 3", False, "low", "home")
        expected_dict = {
            "task_id": 3,
            "description": "Task 3",
            "completed": False,
            "priority": "low",
            "category": "home"
        }
        self.assertEqual(task.to_dict(), expected_dict)

    def test_from_dict_full(self):
        data = {
            "task_id": 4,
            "description": "Task 4",
            "completed": True,
            "priority": "urgent",
            "category": "personal"
        }
        task = Task.from_dict(data)
        self.assertEqual(task.task_id, 4)
        self.assertEqual(task.description, "Task 4")
        self.assertTrue(task.completed)
        self.assertEqual(task.priority, "urgent")
        self.assertEqual(task.category, "personal")

    def test_from_dict_partial(self):
        data = {
            "task_id": 5,
            "description": "Task 5"
        }
        task = Task.from_dict(data)
        self.assertEqual(task.task_id, 5)
        self.assertEqual(task.description, "Task 5")
        self.assertFalse(task.completed)
        self.assertEqual(task.priority, "normal")
        self.assertEqual(task.category, "general")

    def test_str_incomplete(self):
        task = Task(1, "Buy groceries", priority="high", category="shopping")
        self.assertEqual(str(task), "1. [ ] [HIGH] (shopping) Buy groceries")

    def test_str_completed(self):
        task = Task(2, "Buy milk", completed=True, priority="low")
        self.assertEqual(str(task), "2. [x] [LOW] (general) Buy milk")

if __name__ == "__main__":
    unittest.main()
