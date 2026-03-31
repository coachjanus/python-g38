# 

```py 
from .ui import UI
import typer
from pathlib import Path

from . import config, ERRORS, database as db
from typing import Annotated



app = typer.Typer(help="To-Do CLI Application")

@app.command()
def init(
    db_path: Annotated[
        str, 
        typer.Option("--db-path", "-db", prompt="TODO database location?")
    ] = str(config.DEFAULT_DB_FILE_PATH),
) -> None:

    
    app_init_error = config.init_app(db_path)
    
    if app_init_error:

        typer.secho(f"Creating config file failed with {ERRORS[app_init_error]}", fg=typer.colors.RED)
        raise typer.Exit(1)
    
    db_init_error = db.init_database(Path(db_path))
    if db_init_error:

        typer.secho(f"Creating database failed with {ERRORS[db_init_error]}", fg=typer.colors.RED)
        raise typer.Exit(1)
    

    typer.secho(f"The todo database is {db_path}", fg=typer.colors.GREEN)


@app.command()
def run() -> None:
    """Main application entry point for the todo CLI."""

    ui = UI()
        
    while True:
        
        choice = ui.display_menu()
        
        match choice:
            case '1':
                ui.view()
                
            case '2':
                description = input("Enter task description: ")

                ui.add(description)
                    
            case '3':
                try:
                    task_id = int(input("Enter task ID to mark as completed: "))
                    ui.complete(task_id)
                except ValueError:
                    print("Invalid ID. Please enter a number.")
                    
            case '4':
                try:
                    task_id = int(input("Enter task ID to remove: "))
                    ui.remove(task_id)
                except ValueError:
                    print("Invalid ID. Please enter a number.")
            
            case '5':
                task_id = int(input("Enter task ID to change priority: "))
                ui.new_priority(task_id)

            case '6':
                logger.info("Exiting interactive UI session safely.")
                print("Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter a number between 1 and 5.")


import configparser
from pathlib import Path
from typing import Union
import typer

from todo import DB_WRITE_ERROR, DIR_ERROR, FILE_ERROR, SUCCESS, __app_name__


CONFIG_DIR_PATH = Path(typer.get_app_dir(__app_name__))

CONFIG_FILE_PATH = CONFIG_DIR_PATH / 'config.ini'

DEFAULT_DB_FILE_PATH = Path.home().joinpath("." + Path.home().stem + "_todo.json")

def _init_config_file() -> int:
    try:
        CONFIG_DIR_PATH.mkdir(exist_ok=True)
    except OSError as e:

        return DIR_ERROR
    try:
        CONFIG_FILE_PATH.touch(exist_ok=True)
    except OSError as e:

        return FILE_ERROR
    
    return SUCCESS

def _create_database(db_path: Union[str, Path]) -> int:
    canfig_parser = configparser.ConfigParser()
    canfig_parser['General'] = {"database": str(db_path)}
    
    try:
        with CONFIG_FILE_PATH.open('w') as file:
            canfig_parser.write(file)
    except OSError as e:

        return DB_WRITE_ERROR
    
    return SUCCESS

def init_app(db_path: Union[str, Path]) -> int:
    config_code = _init_config_file()
    if config_code != SUCCESS:
        return config_code
    database_code = _create_database(db_path)
    if database_code != SUCCESS:
        return database_code
    return SUCCESS


import configparser
from pathlib import Path
from . import SUCCESS, DB_WRITE_ERROR
from typing import Union, Annotated

def init_database(db_path: Annotated[Path, "Path to initialize the database"]) -> int:
    try:
        db_path.write_text("[]")
        return SUCCESS
    except OSError:
        return DB_WRITE_ERROR
    
def get_database_path(config_file: Annotated[Union[str, Path], "Path to the config file"]) -> Path:
    config_parser = configparser.ConfigParser()
    config_parser.read(config_file)
    return Path(config_parser["General"]["database"])


from typing import List, Dict, Any, TypeAlias, Union

TodoListDict:TypeAlias = List[Dict[str, Any]]

DictStr: TypeAlias = Union[Dict[str, Any], None]



from todo.aliases import TodoListDict, DictStr
from typing import NamedTuple

class DBResponse(NamedTuple):
    data: TodoListDict
    error: int
    
class TodoResponse(NamedTuple):
    data: DictStr
    error: int



from pathlib import Path
import json
from . import DB_READ_ERROR, DB_WRITE_ERROR, JSON_ERROR, SUCCESS

from .responses import DBResponse

from .task import Task 
from typing import List, Annotated


"""
Dedicated solely to `JSON` storage I/O and handling disk-write exceptions gracefully.
"""

class DBHandler:
    """Handles JSON storage I/O and disk-write exceptions."""
    
    def __init__(self, db_path: Annotated[Path, "Path object mapping to the JSON database location"]) -> None:
        self._db_path = db_path
        
    def save_task_list(self, todo_list: Annotated[List[Task], "List of Task objects to be committed to JSON store"]) -> DBResponse:
        """Saves the task list to the JSON database."""
        try:
            with self._db_path.open("w") as db:
                json.dump([task.to_dict() for task in todo_list], db, indent=4)

            return DBResponse(todo_list, SUCCESS)
        except OSError as e:

            return DBResponse(todo_list, DB_WRITE_ERROR)
    
    def get_task_list(self) -> DBResponse:
        """Retrieves the task list from the JSON database."""
        try:
            with self._db_path.open("r") as db:
                data = json.load(db)
                try:
                    tasks = [Task.from_dict(item) for item in data]

                    return DBResponse(tasks, SUCCESS)
                except json.JSONDecodeError as e:

                    return DBResponse([], JSON_ERROR)
        except OSError as e:

            return DBResponse([], DB_READ_ERROR)


from typing import Annotated

class Task:
    
    def __init__(self, task_id: Annotated[int, "Task ID"], description: Annotated[str, "Task description"], completed: Annotated[bool, "Completion status"] = False, priority: Annotated[str, "Priority level"] = "normal", category: Annotated[str, "Task category"] = "general") -> None:
        self.task_id = task_id
        self.description = description
        self.completed = completed
        self.priority = priority
        self.category = category
        
    def to_dict(self) -> dict:
        return {
            "task_id": self.task_id,
            "description": self.description,
            "completed": self.completed,
            "priority": self.priority,
            "category": self.category
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        return cls(
            task_id=data["task_id"],
            description=data["description"],
            completed=data.get("completed", False),
            priority=data.get("priority", "normal"),
            category=data.get("category", "general")
        )
    
    def __str__(self) -> str:
        status = "[x]" if self.completed else "[ ]"
        return f"{self.task_id}. {status} [{self.priority.upper()}] ({self.category}) {self.description}"


from .task import Task

from pathlib import Path
from .responses import TodoResponse, DBResponse

from .db_handler import DBHandler
from . import SUCCESS, ID_ERROR
from typing import Dict, Annotated


class TodoList:

    def __init__(self, db_path: Annotated[Path, "Path to the JSON database file"]) -> None:
        self._db_handler = DBHandler(db_path)
        response = self._db_handler.get_task_list()
        self._tasks: Dict[int, Task] = {task.task_id: task for task in response.data}
        self._next_id = 1 if not self._tasks else max(self._tasks.keys()) + 1

        
        
    def add_task(self, description: Annotated[str, "Task description"], priority: Annotated[str, "Priority level (low, normal, high, urgent)"] = "normal", category: Annotated[str, "Task category"] = "general") -> TodoResponse:
        task_id = self._next_id
        new_task = Task(task_id, description, priority=priority, category=category)
        
        self._tasks[task_id] = new_task
        self._next_id += 1

        response = self._db_handler.save_task_list(list(self._tasks.values()))
        if response.error == SUCCESS:

        return TodoResponse(new_task, response.error)
        
    def list_tasks(self)->DBResponse:
        return DBResponse(list(self._tasks.values()), SUCCESS)

    def remove_task(self, task_id: int) -> TodoResponse:
        if task_id in self._tasks:
            task = self._tasks.pop(task_id)
            response = self._db_handler.save_task_list(list(self._tasks.values()))
            if response.error == SUCCESS:

            return TodoResponse(task, response.error)

        return TodoResponse(None, ID_ERROR)
    
    def mark_completed(self, task_id: int) -> TodoResponse:
        if task_id in self._tasks:
            task = self._tasks[task_id]
            task.completed = True
            response = self._db_handler.save_task_list(list(self._tasks.values()))
            if response.error == SUCCESS:

            return TodoResponse(task, response.error)

        return TodoResponse(None, ID_ERROR)
    
    def set_priority(self, task_id: int, priority: str) -> TodoResponse:
        if task_id in self._tasks:
            task = self._tasks[task_id]
            task.priority = priority
            response = self._db_handler.save_task_list(list(self._tasks.values()))
            if response.error == SUCCESS:

            return TodoResponse(task, response.error)

        return TodoResponse(None, ID_ERROR)


from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from .todo_list import TodoList
from .priority import Priority
from . import config, ERRORS, SUCCESS, database as db
import typer


class UI:
    
    def __init__(self) -> None:
        self.todo_list = self.get_tasks()
        self.console = Console()
        
    def get_tasks(self) -> TodoList:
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
        

```