import configparser
from pathlib import Path
from . import SUCCESS, DB_WRITE_ERROR
from typing import Union, Annotated

def init_database(db_path: Annotated[Path, "Path to initialize the database"]) -> int:
    try:
        db_path.write_text("[]")
        return SUCCESS
    except OSError:
        return DB_WRITE_ERROR
    
def get_database_path(config_file: Annotated[Union[str, Path], "Path to the config file"]) -> Path:
    config_parser = configparser.ConfigParser()
    config_parser.read(config_file)
    return Path(config_parser["General"]["database"])