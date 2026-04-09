import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pytest
import json
from todo import SUCCESS, DB_WRITE_ERROR, DB_READ_ERROR
from todo.db_handler import DBHandler
from todo.task import Task
from todo.priority import Priority

@pytest.fixture
def get_database_path(tmp_path):
    # tmp_path is a built-in pytest fixture providing a temporary directory
    db_file = tmp_path / "test_db.json"
    # Ensure it starts with an empty JSON array, mimicking an empty DB
    with db_file.open("w") as f:
        json.dump([], f)
    return db_file

@pytest.fixture
def handler(get_database_path):
    return DBHandler(get_database_path)

def test_db_handler(handler):
    db_response = handler.get_task_list()
    assert db_response.error == SUCCESS
    assert db_response.data == []

def test_db_handler_save_task_list(handler):
    task = Task("Test Task", Priority.NORMAL)
    db_response = handler.save_task_list([task])
    assert db_response.error == SUCCESS
    assert db_response.data == [task]

def test_db_handler_save_task_list_error(handler, monkeypatch):
    def mock_open(*args, **kwargs):
        raise OSError("Mock write error")
    monkeypatch.setattr("pathlib.Path.open", mock_open)

    task = Task("Test Task", Priority.NORMAL)
    db_response = handler.save_task_list([task])
    assert db_response.error == DB_WRITE_ERROR
    assert db_response.data == [task]

def test_db_handler_get_task_list_error(handler, monkeypatch):
    def mock_open(*args, **kwargs):
        raise OSError("Mock read error")
    monkeypatch.setattr("pathlib.Path.open", mock_open)

    db_response = handler.get_task_list()
    assert db_response.error == DB_READ_ERROR
    assert db_response.data == []