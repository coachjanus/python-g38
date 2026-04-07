from pathlib import Path
import json
from . import DB_READ_ERROR, DB_WRITE_ERROR, JSON_ERROR, SUCCESS

from .responses import DBResponse

from .task import Task 
from typing import List, Annotated
from .aliases import TodoListDict

from .logger import get_logger

logger = get_logger(__name__)

"""
Dedicated solely to `JSON` storage I/O and handling disk-write exceptions gracefully.
"""

class DBHandler:
    """Handles JSON storage I/O and disk-write exceptions."""
    
    def __init__(self, db_path: Annotated[Path, "Path object mapping to the JSON database location"]) -> None:
        self._db_path = db_path
        
    def save_task_list(self, todo_list: Annotated[TodoListDict, "List of Task objects to be committed to JSON store"]) -> DBResponse:
        """Saves the task list to the JSON database."""
        try:
            with self._db_path.open("w") as db:
                json.dump([task.to_dict() for task in todo_list], db, indent=4)
            logger.info("Task list successfully saved to database.")
            return DBResponse(todo_list, SUCCESS)
        except OSError as e:
            logger.error("Failed to save task list to database.")
            return DBResponse(todo_list, DB_WRITE_ERROR)
    
    def get_task_list(self) -> DBResponse:
        """Retrieves the task list from the JSON database."""
        try:
            with self._db_path.open("r") as db:
                data = json.load(db)
                try:
                    tasks = [Task.from_dict(item) for item in data]
                    logger.info(f"Successfully retrieved {len(tasks)} tasks from database.") 
                    return DBResponse(tasks, SUCCESS)
                except json.JSONDecodeError as e:
                    logger.error(f"JSON Decode Error retrieving database: {e}")
                    return DBResponse([], JSON_ERROR)
        except OSError as e:
            logger.error(f"OSError occurred while reading database: {e}")   
            return DBResponse([], DB_READ_ERROR)