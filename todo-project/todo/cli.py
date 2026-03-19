
# from .models import TodoList
from .todo_list import TodoList

def display_menu():
    print("\n--- To-Do App ---")
    print("1. View All Tasks")
    print("2. Add New Task")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. Exit")
    

def app():
    # task = Task(1, "Todo something", True)
    # print(task)
    todo_list = TodoList()
    # todo_list.add_task("Todo something")
    # todo_list.add_task("Todo something other")
    
    # # print(todo_list.list_tasks())
    # tasks = todo_list.list_tasks()
    # for task in tasks:
    #     print(task)
        
    # todo_list.mark_completed(1)
    # tasks = todo_list.list_tasks()
    # for task in tasks:
    #     print(task)
        
    # todo_list.remove_task(2)
    # tasks = todo_list.list_tasks()
    # for task in tasks:
    #     print(task)
    # pass
     
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-5): ")
        
        match choice:
            case '1':
                tasks = todo_list.list_tasks()
                if not tasks:
                    print("No tasks found.")
                else:
                    print("\nYour Tasks:")
                    for task in tasks:
                        print(task)
                        
            case '2':
                description = input("Enter task description: ")
                if description.strip():
                    todo_list.add_task(description)
                    print("Task added successfully.")
                else:
                    print("Description cannot be empty.")
                    
            case '3':
                try:
                    task_id = int(input("Enter task ID to mark as completed: "))
                    if todo_list.mark_completed(task_id):
                        print("Task marked as completed.")
                    else:
                        print("Task not found.")
                except ValueError:
                    print("Invalid ID. Please enter a number.")
                    
            case '4':
                try:
                    task_id = int(input("Enter task ID to remove: "))
                    if todo_list.remove_task(task_id):
                        print("Task removed successfully.")
                    else:
                        print("Task not found.")
                except ValueError:
                    print("Invalid ID. Please enter a number.")
            
            case '5':
                print("Goodbye!")
                break
            
            case _:
                print("Invalid choice. Please enter a number between 1 and 5.")