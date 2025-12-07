from typing import List, Optional
from rich.console import Console
from rich.prompt import Prompt, IntPrompt, Confirm
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.box import ROUNDED
import datetime
from datetime import date, timedelta

from task import Task, Priority
from task_manager import TaskManager

# Create a console object for rich printing
console = Console()

def get_priority_from_user() -> Priority:
    """Prompts the user to select a task priority."""
    choices = [p.name.capitalize() for p in Priority]
    choice = Prompt.ask("Choose a priority", choices=choices, default="Medium")
    return Priority[choice.upper()]

def get_due_date_from_user() -> Optional[str]:
    """Prompts the user for a due date."""
    while True:
        date_str = Prompt.ask("Enter due date (YYYY-MM-DD, optional)", default="")
        if not date_str:
            return None
        try:
            datetime.datetime.strptime(date_str, '%Y-%m-%d')
            return date_str
        except ValueError:
            console.print("[red]Invalid date format. Please use YYYY-MM-DD or leave it empty.[/red]")

def get_tags_from_user() -> List[str]:
    """Prompts the user for tags."""
    tags_str = Prompt.ask("Enter tags (comma-separated, optional)", default="")
    return [tag.strip() for tag in tags_str.split(",") if tag.strip()] if tags_str else []

def get_recurrence_from_user() -> Optional[str]:
    """Prompts the user for a recurrence rule."""
    choice = Prompt.ask(
        "Set recurrence (optional)",
        choices=["none", "daily", "weekly", "monthly"],
        default="none"
    )
    return choice if choice != "none" else None

def display_tasks(tasks: List[Task]):
    """Displays a list of tasks in a table."""
    if not tasks:
        console.print("[yellow]No tasks to display.[/yellow]")
        return

    table = Table(show_header=True, header_style="bold magenta", border_style="blue", box=ROUNDED)
    table.add_column("ID", style="dim", width=4, justify="center")
    table.add_column("Status", width=12, justify="center")
    table.add_column("Priority", width=10, justify="center")
    table.add_column("Title", style="bold", width=24)
    table.add_column("Description", width=30)
    table.add_column("Due Date", width=12, justify="center")
    table.add_column("Tags", width=20, justify="center")
    table.add_column("Recurrence", width=12, justify="center")

    for task in tasks:
        status = "✅ Done" if task.completed else "❌ Pending"
        priority_color = { Priority.HIGH: "red", Priority.MEDIUM: "yellow", Priority.LOW: "cyan" }
        prio_str = f"[{priority_color[task.priority]}]{task.priority.name.capitalize()}[/]"
        due_date_str = task.due_date.strftime('%Y-%m-%d') if task.due_date else ""
        tags_str = ", ".join(task.tags)
        recurrence_str = task.recurrence.capitalize() if task.recurrence else ""

        table.add_row(str(task.id), status, prio_str, task.title, task.description, due_date_str, tags_str, recurrence_str)
    
    console.print(table)

def check_reminders(task_manager: TaskManager):
    """Checks for and displays tasks that are due soon."""
    today = date.today()
    tomorrow = today + timedelta(days=1)
    upcoming_tasks = [
        task for task in task_manager.get_all_tasks() 
        if not task.completed and task.due_date and today <= task.due_date <= tomorrow
    ]
    if upcoming_tasks:
        console.print(Panel("[bold yellow]🔔 Upcoming Task Reminders[/bold yellow]", expand=False))
        display_tasks(upcoming_tasks)

def main():
    """Main function to run the interactive CLI application."""
    task_manager = TaskManager()
    
    task_manager.add_task("Buy groceries", "Milk, Bread", Priority.HIGH, "2025-12-15", ["home", "shopping"])
    task_manager.add_task("Code feature", "Implement search", Priority.MEDIUM, (date.today() + timedelta(days=3)).strftime('%Y-%m-%d'), ["work", "coding"])
    task_manager.add_task("Weekly report", "Generate and send sales report", Priority.HIGH, (date.today() + timedelta(days=1)).strftime('%Y-%m-%d'), ["work"], recurrence="weekly")
    task_manager.mark_complete(1)

    check_reminders(task_manager)

    while True:
        menu_text = Text(
            "\n   [1] Add Task"
            "\n   [2] View Tasks"
            "\n   [3] Update Task"
            "\n   [4] Mark Task Complete"
            "\n   [5] Delete Task"
            "\n   [6] Search & Filter"
            "\n   [7] Exit\n",
            justify="left"
        )
        console.print(Panel(menu_text, title="*** Awesome Todo List ***", title_align="center", border_style="blue", padding=(1, 1)))
        choice = Prompt.ask("Choose an option", choices=[str(i) for i in range(1, 8)], default="2")

        if choice == "1": # Add Task
            title = Prompt.ask("Enter task title")
            description = Prompt.ask("Enter task description", default="")
            priority = get_priority_from_user()
            due_date_str = get_due_date_from_user()
            tags = get_tags_from_user()
            recurrence = get_recurrence_from_user()
            
            task_manager.add_task(title, description, priority, due_date_str, tags, recurrence)
            console.print(f"[green]Successfully added task: '{title}'[/green]")

        elif choice == "2": # View Tasks
            display_tasks(task_manager.get_all_tasks())

        elif choice == "3": # Update Task
            task_id = IntPrompt.ask("Enter the ID of the task to update")
            task = task_manager.get_task_by_id(task_id)
            if task:
                title = Prompt.ask("Enter new title", default=task.title)
                description = Prompt.ask("Enter new description", default=task.description)
                priority = get_priority_from_user()
                due_date_str = get_due_date_from_user()
                tags = get_tags_from_user()
                recurrence = get_recurrence_from_user()

                task_manager.update_task(task_id, title, description, priority, due_date_str, tags, recurrence)
                console.print(f"[green]Successfully updated task {task_id}[/green]")
            else:
                console.print(f"[red]Task with ID {task_id} not found.[/red]")

        elif choice == "4": # Mark Complete
            task_id = IntPrompt.ask("Enter the ID of the task to mark as complete")
            if task_manager.mark_complete(task_id):
                console.print(f"[green]Task {task_id} marked as complete.[/green]")
            else:
                console.print(f"[red]Task with ID {task_id} not found.[/red]")

        elif choice == "5": # Delete Task
            task_id = IntPrompt.ask("Enter the ID of the task to delete")
            if task_manager.delete_task(task_id):
                console.print(f"[green]Successfully deleted task {task_id}[/green]")
            else:
                console.print(f"[red]Task with ID {task_id} not found.[/red]")

        elif choice == "6": # Search & Filter
            while True:
                filter_menu = Text(
                    "\n   [1] Search by Keyword\n   [2] Filter by Status\n   [3] Filter by Priority\n   [4] Filter by Tag\n   [5] Sort Tasks\n   [6] Back to Main Menu\n",
                    justify="left"
                )
                console.print(Panel(filter_menu, title="Search & Filter", border_style="green"))
                sub_choice = Prompt.ask("Choose an option", choices=[str(i) for i in range(1, 7)], default="6")

                if sub_choice == "1":
                    keyword = Prompt.ask("Enter keyword to search for")
                    results = task_manager.search_tasks(keyword)
                    display_tasks(results)
                elif sub_choice == "2":
                    is_completed = Confirm.ask("Show only completed tasks?", default=False)
                    results = task_manager.filter_tasks(completed=is_completed)
                    display_tasks(results)
                elif sub_choice == "3":
                    priority = get_priority_from_user()
                    results = task_manager.filter_tasks(priority=priority)
                    display_tasks(results)
                elif sub_choice == "4":
                    tags = get_tags_from_user()
                    if tags:
                        results = task_manager.filter_tasks(tags=tags)
                        display_tasks(results)
                elif sub_choice == "5":
                    sort_key = Prompt.ask("Sort by", choices=["title", "priority", "due_date", "completed"], default="title")
                    reverse = Confirm.ask("Sort in descending order?")
                    sorted_tasks = task_manager.sort_tasks(key=sort_key, reverse=reverse)
                    display_tasks(sorted_tasks)
                elif sub_choice == "6":
                    break
        
        elif choice == "7": # Exit
            console.print("[bold blue]Goodbye![/bold blue]")
            break

if __name__ == "__main__":
    main()