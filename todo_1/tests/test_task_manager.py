import unittest
from src.task import Task, Priority
from src.task_manager import TaskManager

class TestTaskManager(unittest.TestCase):

    def setUp(self):
        """Set up a TaskManager instance before each test."""
        self.task_manager = TaskManager()
        # Add some initial tasks for testing
        self.task1 = self.task_manager.add_task("Buy groceries", "Milk, eggs, bread", priority=Priority.HIGH) # ID 1
        self.task2 = self.task_manager.add_task("Walk the dog") # ID 2, Medium priority
        self.task3 = self.task_manager.add_task("Read a book", "Chapter 1", priority=Priority.LOW) # ID 3
        self.task4 = self.task_manager.add_task("Grocery List Update", "Add cheese", priority=Priority.HIGH) # ID 4
        self.task5 = self.task_manager.add_task("Call Mom", priority=Priority.MEDIUM) # ID 5

        # Mark some tasks for testing completed/incomplete status
        self.task_manager.mark_complete(self.task2.id) # Walk the dog is completed
        self.task_manager.mark_complete(self.task4.id) # Grocery List Update is completed


    def test_initialization(self):
        """Test TaskManager initialization."""
        self.assertEqual(len(self.task_manager.tasks), 5)
        self.assertEqual(self.task_manager.next_id, 6)
        self.assertEqual(self.task_manager.tasks[0].priority, Priority.HIGH)
        self.assertEqual(self.task_manager.tasks[1].priority, Priority.MEDIUM)
        self.assertEqual(self.task_manager.tasks[2].priority, Priority.LOW)

    def test_add_task(self):
        """Test adding a new task with and without priority."""
        initial_count = len(self.task_manager.tasks)
        
        new_task_high = self.task_manager.add_task("High priority task", "Urgent!", priority=Priority.HIGH)
        self.assertEqual(len(self.task_manager.tasks), initial_count + 1)
        self.assertEqual(new_task_high.id, 6) 
        self.assertEqual(new_task_high.priority, Priority.HIGH)

        new_task_default = self.task_manager.add_task("Default priority task")
        self.assertEqual(len(self.task_manager.tasks), initial_count + 2)
        self.assertEqual(new_task_default.id, 7) 
        self.assertEqual(new_task_default.priority, Priority.MEDIUM)

    def test_get_task_by_id(self):
        """Test retrieving a task by its ID."""
        retrieved_task = self.task_manager.get_task_by_id(self.task1.id)
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.title, "Buy groceries")
        self.assertEqual(retrieved_task.priority, Priority.HIGH)

        non_existent_task = self.task_manager.get_task_by_id(999)
        self.assertIsNone(non_existent_task)

    def test_delete_task(self):
        """Test deleting a task by its ID."""
        initial_count = len(self.task_manager.tasks)
        self.assertTrue(self.task_manager.delete_task(self.task2.id))
        self.assertEqual(len(self.task_manager.tasks), initial_count - 1)
        self.assertIsNone(self.task_manager.get_task_by_id(self.task2.id))

        self.assertFalse(self.task_manager.delete_task(999))

    def test_update_task(self):
        """Test updating a task's title, description, and priority."""
        updated_task = self.task_manager.update_task(self.task1.id, title="Updated groceries", description="Milk, eggs, cheese, bread", priority=Priority.MEDIUM)
        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task.title, "Updated groceries")
        self.assertEqual(updated_task.priority, Priority.MEDIUM)

        updated_task_title_prio = self.task_manager.update_task(self.task2.id, title="Walk the doggie", priority=Priority.HIGH)
        self.assertEqual(updated_task_title_prio.priority, Priority.HIGH)

        updated_task_desc_prio = self.task_manager.update_task(self.task3.id, description="Read first two chapters", priority=Priority.HIGH)
        self.assertEqual(updated_task_desc_prio.priority, Priority.HIGH)

        updated_task_prio_only = self.task_manager.update_task(self.task1.id, priority=Priority.LOW)
        self.assertEqual(updated_task_prio_only.priority, Priority.LOW)

        self.assertIsNone(self.task_manager.update_task(999, title="Non-existent", priority=Priority.HIGH))

    def test_mark_complete(self):
        """Test marking a task as complete."""
        self.assertFalse(self.task1.completed)
        completed_task = self.task_manager.mark_complete(self.task1.id)
        self.assertIsNotNone(completed_task)
        self.assertTrue(completed_task.completed)
        self.assertIsNone(self.task_manager.mark_complete(999))

    def test_mark_incomplete(self):
        """Test marking a task as incomplete."""
        self.task_manager.mark_complete(self.task2.id) 
        self.assertTrue(self.task_manager.get_task_by_id(self.task2.id).completed)
        incomplete_task = self.task_manager.mark_incomplete(self.task2.id)
        self.assertIsNotNone(incomplete_task)
        self.assertFalse(incomplete_task.completed)
        self.assertIsNone(self.task_manager.mark_incomplete(999))

    def test_get_all_tasks(self):
        """Test retrieving all tasks and checking their properties, including priority."""
        all_tasks = self.task_manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 5)
        
        task1_from_setup = self.task_manager.get_task_by_id(1)
        self.assertEqual(task1_from_setup.priority, Priority.HIGH)
        
        task2_from_setup = self.task_manager.get_task_by_id(2)
        self.assertEqual(task2_from_setup.priority, Priority.MEDIUM)

        task3_from_setup = self.task_manager.get_task_by_id(3)
        self.assertEqual(task3_from_setup.priority, Priority.LOW)

    def test_get_all_tasks_empty(self):
        """Test retrieving tasks from an empty manager."""
        empty_manager = TaskManager()
        all_tasks = empty_manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 0)
        self.assertEqual(all_tasks, [])
        
    def test_search_tasks_by_keyword(self):
        """Test searching tasks by keyword in title or description."""
        results1 = self.task_manager.search_tasks("groceries")
        self.assertEqual(len(results1), 1)
        self.assertEqual(results1[0].id, 1)

        results2 = self.task_manager.search_tasks("book")
        self.assertEqual(len(results2), 1)
        self.assertEqual(results2[0].id, 3)

        results3 = self.task_manager.search_tasks("Milk")
        self.assertEqual(len(results3), 1)
        self.assertEqual(results3[0].id, 1)
        
        # Task 4: Grocery List Update
        results4 = self.task_manager.search_tasks("List")
        self.assertEqual(len(results4), 1)
        self.assertEqual(results4[0].id, 4)

        # Case-insensitive search
        results_case = self.task_manager.search_tasks("MILK")
        self.assertEqual(len(results_case), 1)
        self.assertEqual(results_case[0].id, 1)

        results_no_match = self.task_manager.search_tasks("nonexistent")
        self.assertEqual(len(results_no_match), 0)

    def test_filter_tasks(self):
        """Test filtering tasks by priority and completion status."""
        # Filter by priority
        high_priority_tasks = self.task_manager.filter_tasks(priority=Priority.HIGH)
        self.assertEqual(len(high_priority_tasks), 1)
        self.assertEqual(high_priority_tasks[0].id, 1) # Buy groceries

        medium_priority_tasks = self.task_manager.filter_tasks(priority=Priority.MEDIUM)
        self.assertEqual(len(medium_priority_tasks), 2) # Walk the dog, Call Mom
        self.assertIn(self.task_manager.get_task_by_id(2), medium_priority_tasks)
        self.assertIn(self.task_manager.get_task_by_id(5), medium_priority_tasks)

        low_priority_tasks = self.task_manager.filter_tasks(priority=Priority.LOW)
        self.assertEqual(len(low_priority_tasks), 1)
        self.assertEqual(low_priority_tasks[0].id, 3) # Read a book

        # Filter by status
        completed_tasks = self.task_manager.filter_tasks(completed=True)
        self.assertEqual(len(completed_tasks), 2) # Walk the dog, Grocery List Update
        self.assertIn(self.task_manager.get_task_by_id(2), completed_tasks)
        self.assertIn(self.task_manager.get_task_by_id(4), completed_tasks)

        pending_tasks = self.task_manager.filter_tasks(completed=False)
        self.assertEqual(len(pending_tasks), 3) # Buy groceries, Read a book, Call Mom
        self.assertIn(self.task_manager.get_task_by_id(1), pending_tasks)
        self.assertIn(self.task_manager.get_task_by_id(3), pending_tasks)
        self.assertIn(self.task_manager.get_task_by_id(5), pending_tasks)

        # Combined filters
        high_priority_completed = self.task_manager.filter_tasks(priority=Priority.HIGH, completed=True)
        self.assertEqual(len(high_priority_completed), 0) # task1 is HIGH prio but pending

        medium_priority_completed = self.task_manager.filter_tasks(priority=Priority.MEDIUM, completed=True)
        self.assertEqual(len(medium_priority_completed), 1)
        self.assertEqual(medium_priority_completed[0].id, 2) # Walk the dog

        # No filter (should return all tasks)
        all_filtered = self.task_manager.filter_tasks()
        self.assertEqual(len(all_filtered), 5)
        
    def test_sort_tasks(self):
        """Test sorting tasks by different criteria."""
        # Sort by title (alphabetical, ascending)
        sorted_by_title_asc = self.task_manager.sort_tasks(key='title', reverse=False)
        self.assertEqual([task.title for task in sorted_by_title_asc], 
                         ["Buy groceries", "Call Mom", "Grocery List Update", "Read a book", "Walk the dog"])

        # Sort by title (alphabetical, descending)
        sorted_by_title_desc = self.task_manager.sort_tasks(key='title', reverse=True)
        self.assertEqual([task.title for task in sorted_by_title_desc], 
                         ["Walk the dog", "Read a book", "Grocery List Update", "Call Mom", "Buy groceries"])

        # Sort by priority (Low to High)
        sorted_by_priority_asc = self.task_manager.sort_tasks(key='priority', reverse=False)
        self.assertEqual([task.priority for task in sorted_by_priority_asc], 
                         [Priority.LOW, Priority.MEDIUM, Priority.MEDIUM, Priority.HIGH, Priority.HIGH])
        # Check order of tasks with same priority (should maintain relative order or sort by title as secondary - default Python sort stability)
        # Tasks with MEDIUM priority: Walk the dog (ID 2), Call Mom (ID 5)
        self.assertEqual(sorted_by_priority_asc[1].id, 2) # Walk the dog (original order)
        self.assertEqual(sorted_by_priority_asc[2].id, 5) # Call Mom

        # Sort by priority (High to Low)
        sorted_by_priority_desc = self.task_manager.sort_tasks(key='priority', reverse=True)
        self.assertEqual([task.priority for task in sorted_by_priority_desc], 
                         [Priority.HIGH, Priority.HIGH, Priority.MEDIUM, Priority.MEDIUM, Priority.LOW])

        # Sort by completed status (Pending first, then Completed)
        sorted_by_completed_asc = self.task_manager.sort_tasks(key='completed', reverse=False)
        self.assertEqual([task.completed for task in sorted_by_completed_asc],
                         [False, False, False, True, True])
        # Check order among pending and completed (should be stable by original insertion order or title)
        # Pending tasks: Buy groceries(1), Read a book(3), Call Mom(5)
        self.assertEqual(sorted_by_completed_asc[0].id, 1)
        self.assertEqual(sorted_by_completed_asc[1].id, 3)
        self.assertEqual(sorted_by_completed_asc[2].id, 5)

        # Sort by completed status (Completed first, then Pending)
        sorted_by_completed_desc = self.task_manager.sort_tasks(key='completed', reverse=True)
        self.assertEqual([task.completed for task in sorted_by_completed_desc],
                         [True, True, False, False, False])

    def test_sort_tasks_default(self):
        """Test default sorting behavior."""
        sorted_tasks = self.task_manager.sort_tasks() # Default key is 'title', reverse=False
        self.assertEqual([task.title for task in sorted_tasks], 
                         ["Buy groceries", "Call Mom", "Grocery List Update", "Read a book", "Walk the dog"])

    def test_sort_tasks_invalid_key(self):
        """Test sorting with an invalid key (should default to title)."""
        sorted_tasks = self.task_manager.sort_tasks(key='invalid_key')
        self.assertEqual([task.title for task in sorted_tasks], 
                         ["Buy groceries", "Call Mom", "Grocery List Update", "Read a book", "Walk the dog"])


if __name__ == '__main__':
    unittest.main()