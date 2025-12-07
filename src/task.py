from enum import Enum, auto
from datetime import date, datetime
from typing import List, Optional, Dict, Any

class Priority(Enum):
    LOW = auto()
    MEDIUM = auto()
    HIGH = auto()

    def __str__(self) -> str:
        return self.name.capitalize()

class Task:
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False, priority: Priority = Priority.MEDIUM, due_date: Optional[date] = None, tags: Optional[List[str]] = None, recurrence: Optional[str] = None):
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
        self.priority = priority
        self.due_date = due_date
        self.tags = tags if tags else []
        self.recurrence = recurrence

    def __repr__(self) -> str:
        status = "[x]" if self.completed else "[ ]"
        due_date_str = f" | Due: {self.due_date.strftime('%Y-%m-%d')}" if self.due_date else ""
        tags_str = f" | Tags: {', '.join(self.tags)}" if self.tags else ""
        recurrence_str = f" | Recurrence: {self.recurrence}" if self.recurrence else ""
        return f"{status} ID: {self.id} | Prio: {self.priority.name.capitalize()} | Title: {self.title}{due_date_str}{tags_str}{recurrence_str} | Description: {self.description}"

