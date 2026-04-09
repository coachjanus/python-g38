
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from .todo_list import TodoList
from .priority import Priority
from . import config, ERRORS, SUCCESS, database as db
import typer
from .logger import get_logger

logger = get_logger(__name__)

class UI:
    
    def __init__(self) -> None:
        self.todo_list = self.get_tasks()
        self.console = Console()
        
    def get_tasks(self) -> TodoList:
        if config.CONFIG_FILE_PATH.exists():
            db_path = db.get_database_path(config.CONFIG_FILE_PATH)
        else:
            logger.error("Initialization failed: Config file not found.")
            typer.secho("Config file not found. Please run todo init", fg=typer.colors.RED)
            raise typer.Exit(1)
        if db_path.exists():
            return TodoList(db_path)
        else:
            logger.error("Initialization failed: Database not found at designated path.")
            typer.secho("Database not found. Please run todo init", fg=typer.colors.RED)
            raise typer.Exit(1)
    
    def display_menu(self) -> str:
        print("\n--- To-Do App ---")
        print("1. View All Tasks")
        print("2. Add New Task")
        print("3. Mark Task as Completed")
        print("4. Remove Task")
        print("5. Change priority")
        print("6. Exit")
        
        return input("\nEnter your choice (1-6): ")
    
    def view(self) -> None:
        """View all tasks"""
        tasks = self.todo_list.list_tasks()
        
        if not tasks.data:
            self.console.print("No tasks found.", style="yellow")
            return
            
        table = Table(title="Your Tasks")
        
        table.add_column("ID", justify="right", style="cyan", no_wrap=True)
        table.add_column("Status", style="red")
        table.add_column("Priority", style="magenta")
        table.add_column("Category", style="blue")
        table.add_column("Description", style="green")
        
        for task in tasks.data:
            status = chr(10060) if task.completed else " "

            table.add_row(str(task.task_id), f"[{status}]", task.priority.upper(), task.category, task.description)
            
        self.console.print(table)
        
    def get_all_task(self) -> None:
        response = self.todo_list.get_tasks()
        if response.error != SUCCESS:
            typer.secho(f"Fetching tasks failed with {ERRORS[response.error]}", fg=typer.colors.RED)
            raise typer.Exit(1)
        else:
            if len(response.data) == 0:
                typer.secho(f"There are no tasks in the todo list", fg=typer.colors.RED)
                # raise typer.Exit(1)
            self.show(response.data)
    
    def add(self, description: str, priority: str = "normal", category: str = "general") -> None:
        """Add a new task"""
        if description.strip():
            response = self.todo_list.add_task(description, priority=priority, category=category)
            if response.error != SUCCESS:
                typer.secho(f"Failed to add task: {ERRORS.get(response.error, 'unknown error')}", fg=typer.colors.RED)
            self.console.print("Task added successfully.", style="bold green")
        else:
            self.console.print("Description cannot be empty.", style="bold red")

    
    
    def complete(self, task_id: int) -> None:
        """Mark a task as completed"""
        response = self.todo_list.mark_completed(task_id)
        if response.error != SUCCESS:
            typer.secho(f"Failed to mark task as completed: {ERRORS.get(response.error, 'unknown error')}", fg=typer.colors.RED)
        else:
            self.console.print("Task marked as completed.", style="bold green")


    def remove(self, task_id: int) -> None:
        """Remove a task"""
        response = self.todo_list.remove_task(task_id)
        if response.error != SUCCESS:
            typer.secho(f"Failed to remove task: {ERRORS.get(response.error, 'unknown error')}", fg=typer.colors.RED)
        else:
            self.console.print("Task removed successfully.", style="bold green")
    
    @staticmethod
    def join_priority() -> str:
        res = ""
        for priority in Priority:
            res += f" {priority.value}: {priority.name}"
        return res
    
    def choose_priority(self) -> str:
        return Prompt.ask("Coose priority: " + UI.join_priority(), default=Priority.NORMAL)
    
    def new_priority(self, task_id: int) -> None:
        priority = self.choose_priority()
        response = self.todo_list.set_priority(task_id, Priority(int(priority)).name)
        if response.error != SUCCESS:
            typer.secho(f"Failed to set priority: {ERRORS.get(response.error, 'unknown error')}", fg=typer.colors.RED)
        else:
            self.console.print("Task changed priority.", style="bold green")
        
