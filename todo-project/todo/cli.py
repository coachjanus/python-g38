
# import logging

from typing_extensions import Annotated

import typer
from .ui import UI
from . import config, ERRORS, database as db
from pathlib import Path

from .logger import get_logger

logger = get_logger(__name__)
# logging.basicConfig(format='%(levelname)s:%(message)s', level=logging.DEBUG)
# logging.basicConfig(filename='todo.log', ncoding='utf-8', level=logging.DEBUG)

app = typer.Typer()

@app.command()
def init(db_path: Annotated[str, typer.Option("--db-path", "-db", prompt="to-do database location?"),]=str(db.DEFAULT_DB_FILE_PATH),) -> None:
   
        """Initialize the todo CLI application."""
        app_init_error = config.init_app(db_path)
        if app_init_error:
            typer.secho(f"Crerating config file failed with {ERRORS[app_init_error]}", fg=typer.colors.RED)
            logger.error(F"Exception {ERRORS[app_init_error]} occurred", exc_info=True)
            raise typer.Exit(1)
        db_init_error = db.init_database(Path(db_path))
        if db_init_error:
            typer.secho(f"Crerating database failed with {ERRORS[db_init_error]}", fg=typer.colors.RED)
            logger.error(F"Exception {ERRORS[db_init_error]} occurred", exc_info=True)
            raise typer.Exit(1)
        typer.secho(f"The todo database is {db_path}", fg=typer.colors.GREEN)

@app.command()
def run():
    ui = UI()
    
    while True:
        match ui.display_menu():
            case '1':
                ui.view()
                        
            case '2':
                description = input("Enter task description: ")
                ui.add(description)
                    
            case '3':
                try:
                    task_id = int(input("Enter task ID to mark as completed: "))
                    ui.complet(task_id)
                except ValueError:
                    logger.warning("User entered invalid task ID for completion.")
                    print("Invalid ID. Please enter a number.")
                    
            case '4':
                try:
                    task_id = int(input("Enter task ID to remove: "))
                    ui.remove(task_id)
                except ValueError:
                    logger.warning("User entered invalid task ID for removal.")
                    print("Invalid ID. Please enter a number.")
            
            case '5':
                try:
                    task_id = int(input("Enter task ID to chage priority: "))
                    ui.new_priority(task_id)
                except ValueError:
                    logger.warning("User entered invalid task ID for priority change.")
                    print("Invalid ID. Please enter a number.")
            
            case '6':
                print("Goodbye!")
                break
            
            case _:
                logger.warning("User entered invalid menu choice.")
                print("Invalid choice. Please enter a number between 1 and 5.")
                
# Logging to a file

# import logging

# logging.basicConfig(format='%(levelname)s:%(message)s', level=logging.DEBUG)
# logging.debug('This message should appear on the console')
# logging.info('So should this')
# logging.warning('And this, too')


# logger = logging.getLogger(__name__)
# logging.basicConfig(filename='todo.log', ncoding='utf-8', level=logging.DEBUG)
# logger.debug('This message should go to the log file')
# logger.info('So should this')
# logger.warning('And this, too')
# logger.error('And non-ASCII stuff, too, like Øresund and Malmö')


# create logger
# logger = logging.getLogger('todo-logger')
# logger.setLevel(logging.DEBUG)

# # create console handler and set level to debug
# ch = logging.StreamHandler()
# ch.setLevel(logging.DEBUG)

# # create formatter
# formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# # add formatter to ch
# ch.setFormatter(formatter)

# # add ch to logger
# logger.addHandler(ch)

# 'application' code
# logger.debug('debug message')
# logger.info('info message')
# logger.warning('warn message')
# logger.error('error message')
# logger.critical('critical message')


# import logging.config

# logging.config.fileConfig('logging.conf')

# # create logger
# logger = logging.getLogger('todoLoggeer')

# # 'application' code
# logger.debug('debug message')
# logger.info('info message')
# logger.warning('warn message')
# logger.error('error message')
# logger.critical('critical message')
