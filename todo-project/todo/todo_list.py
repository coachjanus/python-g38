from .task import Task

from pathlib import Path
from .responses import TodoResponse, DBResponse

from .db_handler import DBHandler
from . import SUCCESS, ID_ERROR
from typing import Dict, Annotated
from .logger import get_logger

logger = get_logger(__name__)

class TodoList:

    def __init__(self, db_path: Annotated[Path, "Path to the JSON database file"]) -> None:
        self._db_handler = DBHandler(db_path)
        response = self._db_handler.get_task_list()
        self._tasks: Dict[int, Task] = {task.task_id: task for task in response.data}
        self._next_id = 1 if not self._tasks else max(self._tasks.keys()) + 1
        logger.info(f"TodoList initialized with {len(self._tasks)} tasks.")
        
        
    def add_task(self, description: Annotated[str, "Task description"], priority: Annotated[str, "Priority level (low, normal, high, urgent)"] = "normal", category: Annotated[str, "Task category"] = "general") -> TodoResponse:
        task_id = self._next_id
        new_task = Task(task_id, description, priority=priority, category=category)
        
        self._tasks[task_id] = new_task
        self._next_id += 1

        response = self._db_handler.save_task_list(list(self._tasks.values()))
        if response.error == SUCCESS:
            logger.info(f"Added new task '{description}' with ID {task_id}.")
        return TodoResponse(new_task, response.error)
        
    def list_tasks(self)->DBResponse:
        return DBResponse(list(self._tasks.values()), SUCCESS)

    def remove_task(self, task_id: int) -> TodoResponse:
        if task_id in self._tasks:
            task = self._tasks.pop(task_id)
            response = self._db_handler.save_task_list(list(self._tasks.values()))
            if response.error == SUCCESS:
                logger.info(f"Removed task ID {task_id}.")
            return TodoResponse(task, response.error)
        logger.warning(f"Failed to remove task ID {task_id}: Not found.")
        return TodoResponse(None, ID_ERROR)
    
    def mark_completed(self, task_id: int) -> TodoResponse:
        if task_id in self._tasks:
            task = self._tasks[task_id]
            task.completed = True
            response = self._db_handler.save_task_list(list(self._tasks.values()))
            if response.error == SUCCESS:
                logger.info(f"Marked task ID {task_id} as completed.")
            return TodoResponse(task, response.error)
        logger.warning(f"Failed to complete task ID {task_id}: Not found.")
        return TodoResponse(None, ID_ERROR)
    
    def set_priority(self, task_id: int, priority: str) -> TodoResponse:
        if task_id in self._tasks:
            task = self._tasks[task_id]
            task.priority = priority
            response = self._db_handler.save_task_list(list(self._tasks.values()))
            if response.error == SUCCESS:
                logger.info(f"Updated priority for task ID {task_id} to '{priority}'.")
            return TodoResponse(task, response.error)
        logger.warning(f"Failed to set priority for task ID {task_id}: Not found.")
        return TodoResponse(None, ID_ERROR)
