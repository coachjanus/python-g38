import logging
import logging.config
import json
from pathlib import Path
import typer
from todo import __app_name__

class ModuleFilter(logging.Filter):
    """Filters out overly verbose telemetry from interactive UI sessions."""
    def __init__(self, ignore_modules: list[str] = None):
        super().__init__()
        self.ignore_modules = ignore_modules or ["todo.cli", "todo.ui"]

    def filter(self, record: logging.LogRecord) -> bool:
        # Return False if the record originates from an ignored module namespace
        return not any(record.name.startswith(mod) for mod in self.ignore_modules)

# def get_logger(module_name: str) -> logging.Logger:
#     """Configures and returns a centralized logger mapping to todo.log."""
#     logger = logging.getLogger(module_name)

#     # Prevent attaching multiple handlers if instantiated repetitively 
#     if not getattr(logger, "_config_loaded", False):
#         config_dir_path = Path(typer.get_app_dir(__app_name__))
#         log_file = config_dir_path / "todo.log"
#         try:
#             # Ensure the config directory exists before placing the log
#             config_dir_path.mkdir(exist_ok=True)
            
#             config_path = Path(__file__).parent / "logging_config.json"
#             with config_path.open("r") as f:
#                 config_dict = json.load(f)
                
#             config_dict["handlers"]["file"]["filename"] = str(log_file)
            
#             logging.config.dictConfig(config_dict)
#             logger._config_loaded = True
#         except OSError:
#             # Simple soft-fail if OS bounds block file I/O for logs
#             pass 

#     return logger



def get_logger(module_name: str) -> logging.Logger:
    """Configures and returns a centralized logger mapping to todo.log."""
    logger = logging.getLogger(module_name)
    logger.setLevel(logging.INFO)
    # Prevent attaching multiple handlers if instantiated repetitively
    if not logger.handlers:
        config_dir_path = Path(typer.get_app_dir(__app_name__))
        log_file = config_dir_path / "todo.log"
    try:
        # Ensure the config directory exists before placing the log
        config_dir_path.mkdir(exist_ok=True)
        file_handler = logging.FileHandler(log_file)
        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s" )
        file_handler.setFormatter(formatter)
        file_handler.addFilter(ModuleFilter())
        logger.addHandler(file_handler)
    except OSError:
        pass # Simple soft-fail if OS bounds block file I/O for logs
    return logger