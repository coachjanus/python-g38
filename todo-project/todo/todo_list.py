# /todo-project/todo/todo_list.py
import json
import os
from pathlib import Path
from .task import Task
from .db_handler import DBHandler
from typing import Dict
from .responses import TodoResponse
from .responses import DBResponse
from . import SUCCESS, ID_ERROR

from .logger import get_logger

logger = get_logger(__name__)

class TodoList:
    
    def __init__(self, db_path: Path)-> None:
        self._db_handler = DBHandler(db_path)
        response = self._db_handler.get_task_list()
        self._tasks:Dict[int, Task] = {task.task_id: task for task in response.data}
        self._next_id = 1 if not self._tasks else max(self._tasks.keys()) + 1
        logger.info(f"TodoList initialized with {len(self._tasks)} tasks.")
        
    def add_task(self, description: str, priority: str = "normal", category: str = "general")-> TodoResponse:
        task_id = self._next_id
        new_task = Task(task_id, description, priority=priority, category=category)
        self._tasks[task_id] = new_task
        
        # self.tasks.append(new_task)
        self._next_id += 1
        response = self._db_handler.save_task_list(list(self._tasks.values()))
        
        # self.save_to_file()
        # return new_task
        if response.error == SUCCESS:
            return TodoResponse(new_task, response.error)
        
    def list_tasks(self)->DBResponse:
        return DBResponse(list(self._tasks.values()), SUCCESS)

    def remove_task(self, task_id: int)->TodoResponse:
        if task_id in self._tasks:
            removed_task = self._tasks.pop(task_id)
            response = self._db_handler.save_task_list(list(self._tasks.values()))
            if response.error == SUCCESS:
                return TodoResponse(removed_task, response.error)
        logger.warning(f"Failed to remove task ID {task_id}: Not found.")
        return TodoResponse(None, ID_ERROR)
    
    def mark_completed(self, task_id: int)->TodoResponse:
        if task_id in self._tasks:
            task = self._tasks[task_id]
            self._tasks[task_id].completed = True
            response = self._db_handler.save_task_list(list(self._tasks.values()))
            if response.error == SUCCESS:
                return TodoResponse(task, response.error)
        
        logger.warning(f"Failed to mark task ID {task_id} as completed: Not found.")
        return TodoResponse(None, ID_ERROR)

    def set_priority(self, task_id: int, priority: str)->TodoResponse:
        if task_id in self._tasks:
            task = self._tasks[task_id]
            self._tasks[task_id].priority = priority
            response = self._db_handler.save_task_list(list(self._tasks.values()))
            if response.error == SUCCESS:
                return TodoResponse(task, response.error)
        logger.warning(f"Failed to set priority for task ID {task_id}: Not found.")
        return TodoResponse(None, ID_ERROR)
    