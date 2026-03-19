from .task import Task

class TodoList:
    
    def __init__(self):
        self.tasks = []
        
    def add_task(self, description: str):
        task_id = 1 if not self.tasks else max(t.task_id for t in self.tasks) + 1
        new_task = Task(task_id, description)
        self.tasks.append(new_task)
        return new_task
        
    def list_tasks(self):
        return self.tasks

    def remove_task(self, task_id: int):
        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                return True
        return False
    
    def mark_completed(self, task_id: int):
        for task in self.tasks:
            if task.task_id == task_id:
                task.completed = True
                return True
        return False