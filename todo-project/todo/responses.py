from typing import Any, Dict, NamedTuple
from .aliases import TodoListDict

class DBResponse(NamedTuple):
    data: TodoListDict
    error: int

class TodoResponse(NamedTuple):
    data: Dict[str, Any]
    error: int