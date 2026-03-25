# 

```py 
class Task:
    
    def __init__(self, task_id: int, description: str, completed: bool = False, priority: str = "normal", category: str = "general"):
        self.task_id = task_id
        self.description = description
        self.completed = completed
        self.priority = priority
        self.category = category
        
    
    def __str__(self):
        status = "[x]" if self.completed else "[ ]"
        return f"{self.task_id}. {status} [{self.priority.upper()}] ({self.category}) {self.description}"


from .task import Task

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
        
        return new_task
        
    def list_tasks(self):
        return self.tasks

    def remove_task(self, task_id: int):
        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                
                return True
        return False
    
    def mark_completed(self, task_id: int):
        for task in self.tasks:
            if task.task_id == task_id:
                task.completed = True
                
                return True
        return False
    
    def set_priority(self, task_id: int, priority: str):
        for task in self.tasks:
            if task.task_id == task_id:
                task.priority = priority
                
                return True
        return False
    
    
from enum import IntEnum

class Priority(IntEnum):
   NORMAL = 0 
   IMPORTANT = 1
   CRITICAL = 2
   


from .ui import UI
import typer
from pathlib import Path


app = typer.Typer(help="To-Do CLI Application")

@app.command()
def init()
    """Initialize the todo CLI application."""
    print("Todo CLI Application Initialized")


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


```