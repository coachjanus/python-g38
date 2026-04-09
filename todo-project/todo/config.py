import configparser
from pathlib import Path
from typing import Union
import typer

from todo import DB_WRITE_ERROR, DIR_ERROR, FILE_ERROR, SUCCESS, __app_name__
from .logger import get_logger

logger = get_logger(__name__)

CONFIG_DIR_PATH = Path(typer.get_app_dir(__app_name__))

CONFIG_FILE_PATH = CONFIG_DIR_PATH / 'config.ini'

DEFAULT_DB_FILE_PATH = Path.home().joinpath("." + Path.home().stem + "_todo.json")

def _init_config_file() -> int:
    try:
        CONFIG_DIR_PATH.mkdir(exist_ok=True)
    except OSError as e:
        logger.error(f"Failed to create config directory: {e}")
        return DIR_ERROR
    try:
        CONFIG_FILE_PATH.touch(exist_ok=True)
    except OSError as e:
        logger.error(f"Failed to create config file: {e}")
        return FILE_ERROR
    
    logger.info("Config file initialized successfully.")
    return SUCCESS

def _create_database(db_path: Union[str, Path]) -> int:
    canfig_parser = configparser.ConfigParser()
    canfig_parser['General'] = {"database": str(db_path)}
    
    try:
        with CONFIG_FILE_PATH.open('w') as file:
            canfig_parser.write(file)
    except OSError as e:
        logger.error(f"Failed to write database config: {e}")
        return DB_WRITE_ERROR
    
    logger.info(f"Database config established mapping to {db_path}")
    return SUCCESS

def init_app(db_path: Union[str, Path]) -> int:
    config_code = _init_config_file()
    if config_code != SUCCESS:
        return config_code
    database_code = _create_database(db_path)
    if database_code != SUCCESS:
        return database_code
    return SUCCESS