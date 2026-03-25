

import typer
from .ui import UI

app = typer.Typer()

@app.command()
def init():
    """Initialize the todo CLI application."""
    print("Todo CLI Application Initialized")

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