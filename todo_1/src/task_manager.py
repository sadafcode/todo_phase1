from typing import List, Optional, Dict, Any
from enum import Enum, auto
from datetime import date, datetime, timedelta

from task import Task, Priority

class TaskManager:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def _parse_date(self, date_str: Optional[str]) -> Optional[date]:
        """Parses a date string (YYYY-MM-DD) into a date object."""
        if not date_str:
            return None
        try:
            return datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            raise ValueError("Invalid date format. Please use YYYY-MM-DD.")

    def add_task(self, title: str, description: str = "", priority: Priority = Priority.MEDIUM, due_date_str: Optional[str] = None, tags: Optional[List[str]] = None, recurrence: Optional[str] = None) -> Task:
        due_date = self._parse_date(due_date_str)
        new_task = Task(id=self.next_id, title=title, description=description, priority=priority, due_date=due_date, tags=tags, recurrence=recurrence)
        self.tasks.append(new_task)
        self.next_id += 1
        return new_task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def delete_task(self, task_id: int) -> bool:
        task_to_delete = self.get_task_by_id(task_id)
        if task_to_delete:
            self.tasks.remove(task_to_delete)
            return True
        return False

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None, priority: Optional[Priority] = None, due_date_str: Optional[str] = None, tags: Optional[List[str]] = None, recurrence: Optional[str] = None) -> Optional[Task]:
        task_to_update = self.get_task_by_id(task_id)
        if task_to_update:
            if title is not None:
                task_to_update.title = title
            if description is not None:
                task_to_update.description = description
            if priority is not None:
                task_to_update.priority = priority
            if due_date_str is not None:
                task_to_update.due_date = self._parse_date(due_date_str)
            if tags is not None:
                task_to_update.tags = tags
            if recurrence is not None:
                task_to_update.recurrence = recurrence
            return task_to_update
        return None

    def mark_complete(self, task_id: int) -> Optional[Task]:
        task_to_update = self.get_task_by_id(task_id)
        if task_to_update:
            task_to_update.completed = True
            
            if task_to_update.recurrence and task_to_update.due_date:
                next_due_date = None
                if task_to_update.recurrence == 'daily':
                    next_due_date = task_to_update.due_date + timedelta(days=1)
                elif task_to_update.recurrence == 'weekly':
                    next_due_date = task_to_update.due_date + timedelta(weeks=1)
                elif task_to_update.recurrence == 'monthly':
                    # This is a simplification, doesn't handle month ends correctly.
                    # For a real app, use a library like dateutil.
                    next_due_date = task_to_update.due_date + timedelta(days=30)
                
                if next_due_date:
                    self.add_task(
                        title=task_to_update.title,
                        description=task_to_update.description,
                        priority=task_to_update.priority,
                        due_date_str=next_due_date.strftime('%Y-%m-%d'),
                        tags=task_to_update.tags,
                        recurrence=task_to_update.recurrence
                    )
            return task_to_update
        return None

    def mark_incomplete(self, task_id: int) -> Optional[Task]:
        task_to_update = self.get_task_by_id(task_id)
        if task_to_update:
            task_to_update.completed = False
            return task_to_update
        return None

    def get_all_tasks(self) -> List[Task]:
        return self.tasks
        
    def search_tasks(self, keyword: str) -> List[Task]:
        """Searches tasks by keyword in title or description (case-insensitive)."""
        keyword_lower = keyword.lower()
        return [
            task for task in self.tasks 
            if keyword_lower in task.title.lower() or keyword_lower in task.description.lower()
        ]
        
    def filter_tasks(self, priority: Optional[Priority] = None, completed: Optional[bool] = None, tags: Optional[List[str]] = None) -> List[Task]:
        """Filters tasks by priority, completion status, and/or tags."""
        filtered_tasks = self.tasks
        
        if priority is not None:
            filtered_tasks = [task for task in filtered_tasks if task.priority == priority]
            
        if completed is not None:
            filtered_tasks = [task for task in filtered_tasks if task.completed == completed]

        if tags is not None:
            filtered_tasks = [task for task in filtered_tasks if set(tags).issubset(set(task.tags))]
            
        return filtered_tasks

    def sort_tasks(self, key: str = 'title', reverse: bool = False) -> List[Task]:
        """Sorts tasks by a specified key: 'title', 'priority', or 'completed'."""
        if key == 'title':
            return sorted(self.tasks, key=lambda task: task.title.lower(), reverse=reverse)
        elif key == 'priority':
            priority_map = {Priority.LOW: 0, Priority.MEDIUM: 1, Priority.HIGH: 2}
            return sorted(self.tasks, key=lambda task: priority_map.get(task.priority, 1), reverse=reverse)
        elif key == 'completed':
            return sorted(self.tasks, key=lambda task: task.completed, reverse=reverse)
        # Due date sorting is deferred to Level 3, but we can include it here for now.
        elif key == 'due_date':
             # Tasks without a due date should be handled gracefully. Let's place them at the end.
             # A None value sorts before any date object in Python, so we use a large sentinel value for None.
            return sorted(self.tasks, key=lambda task: task.due_date if task.due_date else date.max, reverse=reverse)
        else:
            return sorted(self.tasks, key=lambda task: task.title.lower(), reverse=reverse)