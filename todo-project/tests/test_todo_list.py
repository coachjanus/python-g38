import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pytest
import json
from pathlib import Path

from todo.todo_list import TodoList
from todo import SUCCESS, ID_ERROR
from todo.task import Task

@pytest.fixture
def empty_db(tmp_path):
    # tmp_path is a built-in pytest fixture providing a temporary directory
    db_file = tmp_path / "test_db.json"
    # Ensure it starts with an empty JSON array, mimicking an empty DB
    with db_file.open("w") as f:
        json.dump([], f)
    return db_file

@pytest.fixture
def todo_list(empty_db):
    return TodoList(empty_db)

def test_init_empty(todo_list):
    assert len(todo_list.list_tasks().data) == 0
    assert todo_list._next_id == 1

def test_add_task(todo_list):
    response = todo_list.add_task("Test task", priority="high", category="work")
    assert response.error == SUCCESS
    assert response.data is not None
    
    task = response.data
    assert task.description == "Test task"
    assert task.priority == "high"
    assert task.category == "work"
    assert task.task_id == 1
    
    # Verify it was added
    assert len(todo_list.list_tasks().data) == 1
    assert todo_list._next_id == 2

def test_list_tasks(todo_list):
    todo_list.add_task("First task")
    todo_list.add_task("Second task")
    response = todo_list.list_tasks()
    assert response.error == SUCCESS
    assert len(response.data) == 2
    assert response.data[0].description == "First task"
    assert response.data[1].description == "Second task"

def test_remove_task_success(todo_list):
    todo_list.add_task("To be removed")
    response = todo_list.remove_task(1)
    assert response.error == SUCCESS
    assert response.data.description == "To be removed"
    assert len(todo_list.list_tasks().data) == 0

def test_remove_task_not_found(todo_list):
    response = todo_list.remove_task(999)
    assert response.error == ID_ERROR
    assert response.data is None

def test_mark_completed_success(todo_list):
    todo_list.add_task("Incomplete task")
    response = todo_list.mark_completed(1)
    assert response.error == SUCCESS
    assert response.data.completed is True
    
    # Verify in the list
    task_in_list = todo_list.list_tasks().data[0]
    assert task_in_list.completed is True

def test_mark_completed_not_found(todo_list):
    response = todo_list.mark_completed(999)
    assert response.error == ID_ERROR

def test_set_priority_success(todo_list):
    todo_list.add_task("Normal task")
    response = todo_list.set_priority(1, "urgent")
    assert response.error == SUCCESS
    assert response.data.priority == "urgent"
    
    # Verify in the list
    task_in_list = todo_list.list_tasks().data[0]
    assert task_in_list.priority == "urgent"

def test_set_priority_not_found(todo_list):
    response = todo_list.set_priority(999, "urgent")
    assert response.error == ID_ERROR
