class Task:
    
    def __init__(self, task_id, description, completed=False, priority: str = "normal", category:str = "general"):
        self.task_id = task_id
        self.description = description
        self.completed = completed
        self.priority = priority
        self.category = category
        
    def to_dict(self):
        return {
        "task_id": self.task_id,
        "description": self.description,
        "completed": self.completed,
        "priority": self.priority,
        "category": self.category
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        return cls(
        task_id=data["task_id"],
        description=data["description"],
        completed=data.get("completed", False),
        priority=data.get("priority", "normal"),
        category=data.get("category", "general")
        )
    
    def __str__(self):
        status = "[x]" if self.completed else "[ ]"
        return  f"{self.task_id}. {status} [{self.priority.upper()}] ({self.category}) {self.description}"