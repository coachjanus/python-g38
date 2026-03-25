class Task:
    
    def __init__(self, task_id, description, completed=False, priority: str = "normal", category:str = "general"):
        self.task_id = task_id
        self.description = description
        self.completed = completed
        self.priority = priority
        self.category = category

    
    def __str__(self):
        status = "[x]" if self.completed else "[ ]"
        return  f"{self.task_id}. {status} [{self.priority.upper()}] ({self.category}) {self.description}"