from typing import Annotated

class Task:
    
    def __init__(self, task_id: Annotated[int, "Task ID"], description: Annotated[str, "Task description"], completed: Annotated[bool, "Completion status"] = False, priority: Annotated[str, "Priority level"] = "normal", category: Annotated[str, "Task category"] = "general") -> None:
        self.task_id = task_id
        self.description = description
        self.completed = completed
        self.priority = priority
        self.category = category
        
    def to_dict(self) -> dict:
        return {
            "task_id": self.task_id,
            "description": self.description,
            "completed": self.completed,
            "priority": self.priority,
            "category": self.category
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        return cls(
            task_id=data["task_id"],
            description=data["description"],
            completed=data.get("completed", False),
            priority=data.get("priority", "normal"),
            category=data.get("category", "general")
        )
    
    def __str__(self) -> str:
        status = "[x]" if self.completed else "[ ]"
        return f"{self.task_id}. {status} [{self.priority.upper()}] ({self.category}) {self.description}"
