import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import pytest
from pathlib import Path
from todo.database import init_database, get_database_path
from todo import SUCCESS, DB_WRITE_ERROR

def test_init_database_success(tmp_path):
    db_path = tmp_path / "todo.json"
    result = init_database(db_path)
    
    assert result == SUCCESS
    assert db_path.exists()
    assert db_path.read_text() == "[]"

def test_init_database_fail(tmp_path):
    # tmp_path is a directory itself. Writing to it directly as a file will raise an OSError.
    db_path = tmp_path
    result = init_database(db_path)
    
    assert result == DB_WRITE_ERROR

def test_get_database_path(tmp_path):
    config_file = tmp_path / "config.ini"
    config_file.write_text("[General]\ndatabase = /test/path/db.json")
    
    path = get_database_path(config_file)
    
    assert isinstance(path, Path)
    assert str(path) == "/test/path/db.json"

