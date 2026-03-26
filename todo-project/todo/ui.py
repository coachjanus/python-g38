from .todo_list import TodoList

from . import config, database as db

from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

from rich.prompt import Prompt
from .priority import Priority
import typer

class UI:
    
    def __init__(self):
        self.todo_list = self.get_tasks()
        self.console = Console()
        
    def get_tasks(self):
        if config.CONFIG_FILE_PATH.exists():
            db_path = db.get_database_path(config.CONFIG_FILE_PATH)
        else:
            typer.secho("Config file not found. Please run todo init", fg=typer.colors.RED)
            raise typer.Exit(1)
        if db_path.exists():
            return TodoList(db_path)
        else:
            typer.secho("Database not found. Please run todo init", fg=typer.colors.RED)
            raise typer.Exit(1)

    def display_menu(self):
        print("\n--- To-Do App ---")
        print("1. View All Tasks")
        print("2. Add New Task")
        print("3. Mark Task as Completed")
        print("4. Remove Task")
        print("5. Change priority")
        print("6. Exit")
        return input("\nEnter your choice (1-6): ")
    
    def view(self):
        """View all tasks"""
        tasks = self.todo_list.list_tasks()
        
        if not tasks:
            self.console.print("No tasks found.", style="yellow")
            return
        
        table = Table(title="Your Tasks")
        
        table.add_column("ID", justify="right", style="cyan", no_wrap=True)
        table.add_column("Status", style="red")
        table.add_column("Priority", style="magenta")
        table.add_column("Category", style="blue")
        table.add_column("Description", style="green")
        
        for task in tasks:
            status = chr(10060) if task.completed else " "
            table.add_row(str(task.task_id), f"[{status}]", task.priority.upper(), task.category, task.description)
            
        self.console.print(table)
    
    def add(self, description: str, priority: str = "normal", category: str = "general"):
        """Add a new task"""
        if description.strip():
            self.todo_list.add_task(description, priority=priority, category=category)
            self.console.print("Task added successfully.", style="bold green")
        else:
            self.console.print("Description cannot be empty.", style="bold red")
    
    def complet(self, task_id):
        """Mark a task as completed"""
        if self.todo_list.mark_completed(task_id):
            self.console.print("Task marked as completed.", style="bold green")
        else:
            self.console.print("Task not found.", style="bold red")
    
    def remove(self, task_id):
        """Remove a task"""
        if self.todo_list.remove_task(task_id):
            self.console.print("Task removed successfully.", style="bold green")
        else:
            self.console.print("Task not found.", style="bold red")

    @staticmethod
    def join_priority():
        res = ""
        for priority in Priority:
            res += f" {priority.value}: {priority.name}"
        return res
    
    def choose_priority(self):
        return Prompt.ask("Coose priority: " + UI.join_priority(), default=Priority.NORMAL)
    
    def new_priority(self, task_id):
        priority = self.choose_priority()
        if self.todo_list.set_priority(task_id, Priority(int(priority)).name):
            self.console.print("Task changed priority.", style="bold green")
        else:
            self.console.print("Task not found.", style="bold red")
            
    def get_tasks(self):
        if config.CONFIG_FILE_PATH.exists():
            db_path = db.get_database_path(config.CONFIG_FILE_PATH)
        else:
            typer.secho("Config file not found. Please run todo init", fg=typer.colors.RED)
            raise typer.Exit(1)
        if db_path.exists():
            return TodoList(db_path)
        else:
            typer.secho("Database not found. Please run todo init", fg=typer.colors.RED)
            raise typer.Exit(1)