class TaskNode:
    def __init__(self, title: str, priority: str, status: str = "Pendiente"):
        self.title = title
        self.priority = priority
        self.status = status
        self.next = None

    def __str__(self):
        return f"[{self.priority}] {self.title} - {self.status}"
