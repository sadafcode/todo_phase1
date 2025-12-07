import unittest
from src.task import Task, Priority
from datetime import date, datetime

class TestTask(unittest.TestCase):

    def test_task_creation(self):
        task = Task(id=1, title="Buy groceries", description="Milk, eggs, bread", priority=Priority.HIGH, due_date=date(2025, 12, 15))
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "Milk, eggs, bread")
        self.assertFalse(task.completed)
        self.assertEqual(task.priority, Priority.HIGH)
        self.assertEqual(task.due_date, date(2025, 12, 15))

    def test_task_creation_defaults(self):
        task = Task(id=2, title="Walk the dog")
        self.assertEqual(task.id, 2)
        self.assertEqual(task.title, "Walk the dog")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)
        self.assertEqual(task.priority, Priority.MEDIUM) # Check default priority
        self.assertIsNone(task.due_date) # Check default due_date

    def test_task_completed_status(self):
        task = Task(id=3, title="Read a book")
        self.assertFalse(task.completed)
        task.completed = True
        self.assertTrue(task.completed)

    def test_task_representation(self):
        task_pending = Task(id=4, title="Pay bills", description="Electricity and internet", priority=Priority.LOW, due_date=date(2025, 12, 10))
        self.assertEqual(str(task_pending), "[ ] ID: 4 | Prio: Low | Title: Pay bills | Due: 2025-12-10 | Description: Electricity and internet")

        task_completed = Task(id=5, title="Clean room", completed=True, priority=Priority.HIGH)
        self.assertEqual(str(task_completed), "[x] ID: 5 | Prio: High | Title: Clean room | Description: ")

if __name__ == '__main__':
    unittest.main()
