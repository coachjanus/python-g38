
from todo.aliases import TodoListDict, DictStr
from typing import NamedTuple

class DBResponse(NamedTuple):
    data: TodoListDict
    error: int
    
class TodoResponse(NamedTuple):
    data: DictStr
    error: int


