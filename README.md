# 

```py 
# /todo-project/todo/task.py
class Task:
    
    def __init__(self, task_id: int, description: str, completed: bool = False, priority: str = "normal", category: str = "general"):
        self.task_id = task_id
        self.description = description
        self.completed = completed
        self.priority = priority
        self.category = category
        
    def to_dict(self):
        return {
            "task_id": self.task_id,
            "description": self.description,
            "completed": self.completed,
            "priority": self.priority,
            "category": self.category
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            task_id=data["task_id"],
            description=data["description"],
            completed=data.get("completed", False),
            priority=data.get("priority", "normal"),
            category=data.get("category", "general")
        )
    
    def __str__(self):
        status = "[x]" if self.completed else "[ ]"
        return f"{self.task_id}. {status} [{self.priority.upper()}] ({self.category}) {self.description}"

# /todo-project/todo/todo_list.py
from .task import Task
import json
import os
from typing import List 
from pathlib import Path
class TodoList:
    
    def __init__(self, db_path:Path):
        self.db_path = db_path
        self.tasks: List[Task] = []
        self.load_from_file()
        
    def add_task(self, description: str, priority: str = "normal", category: str = "general"):
        task_id = 1 if not self.tasks else max(t.task_id for t in self.tasks) + 1
        new_task = Task(task_id, description, priority=priority, category=category)
        self.tasks.append(new_task)
        self.save_to_file()
        return new_task
        
    def list_tasks(self):
        return self.tasks

    def remove_task(self, task_id: int):
        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                self.save_to_file()
                return True
        return False
    
    def mark_completed(self, task_id: int):
        for task in self.tasks:
            if task.task_id == task_id:
                task.completed = True
                self.save_to_file()
                return True
        return False
    
    def set_priority(self, task_id: int, priority: str):
        for task in self.tasks:
            if task.task_id == task_id:
                task.priority = priority
                self.save_to_file()
                return True
        return False
    
    def save_to_file(self):
        with open(self.db_path, 'w') as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=4)
            
    def load_from_file(self):
        if os.path.exists(self.db_path):
            try:
                with open(self.db_path, 'r') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(item) for item in data]
            except (json.JSONDecodeError, ValueError):
                self.tasks = []


from enum import IntEnum

class Priority(IntEnum):
   NORMAL = 0 
   IMPORTANT = 1
   CRITICAL = 2
   
# 
import configparser
from pathlib import Path
import typer

from todo import DB_WRITE_ERROR, DIR_ERROR, FILE_ERROR, SUCCESS, __app_name__

CONFIG_DIR_PATH = Path(typer.get_app_dir(__app_name__))

CONFIG_FILE_PATH = CONFIG_DIR_PATH / 'config.ini'

DEFAULT_DB_FILE_PATH = Path.home().joinpath("." + Path.home().stem + "_todo.json")

def _init_config_file():
    try:
        CONFIG_DIR_PATH.mkdir(exist_ok=True)
    except OSError:
        return DIR_ERROR
    try:
        CONFIG_FILE_PATH.touch(exist_ok=True)
    except OSError:
        return FILE_ERROR
    
    return SUCCESS

def _create_database(db_path):
    canfig_parser = configparser.ConfigParser()
    canfig_parser['General'] = {"database": db_path}
    
    try:
        with CONFIG_FILE_PATH.open('w') as file:
            canfig_parser.write(file)
    except OSError:
        return DB_WRITE_ERROR
    return SUCCESS

def init_app(db_path):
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

def init_database(db_path: Path):
    try:
        db_path.write_text("[]")
        return SUCCESS
    except OSError:
        return DB_WRITE_ERROR
    
def get_database_path(config_file):
    config_parser = configparser.ConfigParser()
    config_parser.read(config_file)
    return Path(config_parser["General"]["database"])

from .ui import UI
import typer
from pathlib import Path

from . import config, ERRORS, database as db

app = typer.Typer(help="To-Do CLI Application")

@app.command()
def init(
    db_path = typer.Option(
        str(config.DEFAULT_DB_FILE_PATH), 
        prompt="TODO database location?")):
    
    """Initialize the todo CLI application."""
    
    app_init_error = config.init_app(db_path)
    
    if app_init_error:
        typer.secho(f"Crerating config file failed with {ERRORS[app_init_error]}", fg=typer.colors.RED)
        raise typer.Exit(1)
    
    db_init_error = db.init_database(Path(db_path))
    if db_init_error:
        typer.secho(f"Crerating database failed with {ERRORS[db_init_error]}", fg=typer.colors.RED)
        raise typer.Exit(1)
    
    typer.secho(f"The todo database is {db_path}", fg=typer.colors.GREEN)


@app.command()
def run():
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
                print("Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter a number between 1 and 5.")

from .ui import UI
import typer
from pathlib import Path

from . import config, ERRORS, database as db

app = typer.Typer(help="To-Do CLI Application")

@app.command()
def init(
    db_path = typer.Option(
        str(config.DEFAULT_DB_FILE_PATH), 
        prompt="TODO database location?")):
    
    """Initialize the todo CLI application."""
    
    app_init_error = config.init_app(db_path)
    
    if app_init_error:
        typer.secho(f"Crerating config file failed with {ERRORS[app_init_error]}", fg=typer.colors.RED)
        raise typer.Exit(1)
    
    db_init_error = db.init_database(Path(db_path))
    if db_init_error:
        typer.secho(f"Crerating database failed with {ERRORS[db_init_error]}", fg=typer.colors.RED)
        raise typer.Exit(1)
    
    typer.secho(f"The todo database is {db_path}", fg=typer.colors.GREEN)


@app.command()
def run():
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
                print("Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter a number between 1 and 5.")



__app_name__ = "todo"
__version__ = "0.1"

# коди повернення за допомогою range() призначаємо їм цілі числа.
(
    SUCCESS,
    DIR_ERROR,
    FILE_ERROR,
    DB_READ_ERROR,
    DB_WRITE_ERROR,
    JSON_ERROR,
    ID_ERROR,
) = range(7)

ERRORS = {
    DIR_ERROR: "config directory error",
    FILE_ERROR: "config file error",
    DB_READ_ERROR: "database read error",
    DB_WRITE_ERROR: "database write error",
    ID_ERROR: "to-do id error",
}

MESSAGES = {
    SUCCESS: "operation successful",
    ERRORS[DIR_ERROR]: "config directory error",
    ERRORS[FILE_ERROR]: "config file error",
    ERRORS[DB_READ_ERROR]: "database read error",
    ERRORS[DB_WRITE_ERROR]: "database write error",
    ERRORS[ID_ERROR]: "to-do id error",
}
```

