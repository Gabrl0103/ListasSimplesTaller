class Node:
    def __init__(self, task_id: int, title: str, priority: str, category: str):
        self.task_id = task_id
        self.title = title
        self.priority = priority
        self.category = category
        self.completed = False
        self.next = None

    def to_dict(self) -> dict:
        return {
            "task_id": self.task_id,
            "title": self.title,
            "priority": self.priority,
            "category": self.category,
            "completed": self.completed,
        }
