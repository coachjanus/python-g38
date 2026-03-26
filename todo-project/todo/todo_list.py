# /todo-project/todo/todo_list.py
import json
import os
from pathlib import Path
from .task import Task

class TodoList:
    
    def __init__(self, db_path):
        self.db_path = db_path
        self.tasks = []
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