

from typing_extensions import Annotated

import typer
from .ui import UI
from . import config, ERRORS, database as db
from pathlib import Path

app = typer.Typer()

@app.command()
def init(db_path: Annotated[str, typer.Option("--db-path", "-db", prompt="to-do database location?"),]=str(db.DEFAULT_DB_FILE_PATH),) -> None:
   
        """Initialize the todo CLI application."""
        app_init_error = config.init_app(db_path)
        if app_init_error:
            typer.secho(f"Crerating config file failed with {ERRORS[app_init_error]}", fg=typer.colors.RED)
            raise typer.Exit(1)
        db_init_error = db.init_database(Path(db_path))
        if db_init_error:
            typer.secho(f"Crerating database failed with {ERRORS[db_init_error]}", fg=typer.colors.RED)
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
                    print("Invalid ID. Please enter a number.")
                    
            case '4':
                try:
                    task_id = int(input("Enter task ID to remove: "))
                    ui.remove(task_id)
                except ValueError:
                    print("Invalid ID. Please enter a number.")
            
            case '5':
                try:
                    task_id = int(input("Enter task ID to chage priority: "))
                    ui.new_priority(task_id)
                except ValueError:
                    print("Invalid ID. Please enter a number.")
            
            case '6':
                print("Goodbye!")
                break
            
            case _:
                print("Invalid choice. Please enter a number between 1 and 5.")