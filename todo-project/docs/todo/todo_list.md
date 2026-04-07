Module todo.todo_list
=====================

Classes
-------

`TodoList(db_path: pathlib.Path)`
:   

    ### Methods

    `add_task(self, description: str, priority: str = 'normal', category: str = 'general') ‑> todo.responses.TodoResponse`
    :

    `list_tasks(self) ‑> todo.responses.DBResponse`
    :

    `mark_completed(self, task_id: int) ‑> todo.responses.TodoResponse`
    :

    `remove_task(self, task_id: int) ‑> todo.responses.TodoResponse`
    :

    `set_priority(self, task_id: int, priority: str) ‑> todo.responses.TodoResponse`
    :