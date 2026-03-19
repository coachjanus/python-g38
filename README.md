```py

"""
todo/cli.py
Command-line interface for todo application
"""

from models import TodoList

def display_menu():
    print("\n--- To-Do App ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. Exit")

def app():
    todo_list = TodoList()
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            tasks = todo_list.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\nYour Tasks:")
                for task in tasks:
                    print(task)
        elif choice == '2':
            description = input("Enter task description: ")
            if description.strip():
                todo_list.add_task(description)
                print("Task added successfully.")
            else:
                print("Description cannot be empty.")
        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to mark as completed: "))
                if todo_list.mark_completed(task_id):
                    print("Task marked as completed.")
                else:
                    print("Task not found.")
            except ValueError:
                print("Invalid ID. Please enter a number.")
        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to remove: "))
                if todo_list.remove_task(task_id):
                    print("Task removed successfully.")
                else:
                    print("Task not found.")
            except ValueError:
                print("Invalid ID. Please enter a number.")
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

 """
todo/models.py
Data models for todo application
"""


import os
from typing import List

class Task:
    def __init__(self, task_id: int, description: str, completed: bool = False):
        self.task_id = task_id
        self.description = description
        self.completed = completed
        
        
    def __str__(self):
        status = "[x]" if self.completed else "[ ]"
        return f"{self.task_id}. {status} {self.description}"

class TodoList:
    def __init__(self):

        self.tasks: List[Task] = []

        
    def add_task(self, description: str):
        task_id = 1 if not self.tasks else max(t.task_id for t in self.tasks) + 1
        new_task = Task(task_id, description)
        self.tasks.append(new_task)
        return new_task
        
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
        
    def list_tasks(self):
        return self.tasks


 ```