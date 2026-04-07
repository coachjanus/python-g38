Module todo.db_handler
======================

Variables
---------

`logger`
:   Dedicated solely to `JSON` storage I/O and handling disk-write exceptions gracefully.

Classes
-------

`DBHandler(db_path: Annotated[pathlib.Path, 'Path object mapping to the JSON database location'])`
:   Handles JSON storage I/O and disk-write exceptions.

    ### Methods

    `get_task_list(self) ‑> todo.responses.DBResponse`
    :   Retrieves the task list from the JSON database.

    `save_task_list(self, todo_list: Annotated[List[Dict[str, Any]], 'List of Task objects to be committed to JSON store']) ‑> todo.responses.DBResponse`
    :   Saves the task list to the JSON database.