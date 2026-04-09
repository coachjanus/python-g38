from .ui import UI
import typer
from pathlib import Path

from . import config, ERRORS, database as db
from typing import Annotated
from .logger import get_logger

logger = get_logger(__name__)


app = typer.Typer(help="To-Do CLI Application")

@app.command()
def init(
    db_path: Annotated[
        str, 
        typer.Option("--db-path", "-db", prompt="TODO database location?")
    ] = str(config.DEFAULT_DB_FILE_PATH),
) -> None:

    
    app_init_error = config.init_app(db_path)
    
    if app_init_error:
        logger.error(f"Creating config file failed with {ERRORS[app_init_error]}")
        typer.secho(f"Creating config file failed with {ERRORS[app_init_error]}", fg=typer.colors.RED)
        raise typer.Exit(1)
    
    db_init_error = db.init_database(Path(db_path))
    if db_init_error:
        logger.error(f"Creating database failed with {ERRORS[db_init_error]}")
        typer.secho(f"Creating database failed with {ERRORS[db_init_error]}", fg=typer.colors.RED)
        raise typer.Exit(1)
    
    logger.info(f"Database initialized successfully mapping to {db_path}")
    typer.secho(f"The todo database is {db_path}", fg=typer.colors.GREEN)


@app.command()
def run() -> None:
    """Main application entry point for the todo CLI."""
    logger.info("Starting interactive UI session.")
    ui = UI()
        
    while True:
        
        choice = ui.display_menu()
        
        match choice:
            case '1':
                ui.view()
                
            case '2':
                description = input("Enter task description: ")

                ui.add(description)
                    
            case '3':
                try:
                    task_id = int(input("Enter task ID to mark as completed: "))
                    ui.complete(task_id)
                except ValueError:
                    print("Invalid ID. Please enter a number.")
                    
            case '4':
                try:
                    task_id = int(input("Enter task ID to remove: "))
                    ui.remove(task_id)
                except ValueError:
                    print("Invalid ID. Please enter a number.")
            
            case '5':
                task_id = int(input("Enter task ID to change priority: "))
                ui.new_priority(task_id)

            case '6':
                logger.info("Exiting interactive UI session safely.")
                print("Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter a number between 1 and 5.")