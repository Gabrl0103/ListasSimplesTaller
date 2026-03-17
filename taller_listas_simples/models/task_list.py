from models.task_node import TaskNode


class TaskList:
    def __init__(self):
        self.head = None
        self.size = 0

    def add_task(self, title: str, priority: str):
        new_node = TaskNode(title, priority)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

        self.size += 1

    def complete_task(self, title: str) -> bool:
        current = self.head
        while current is not None:
            if current.title == title:
                current.status = "Completada"
                return True
            current = current.next
        return False

    def delete_task(self, title: str) -> bool:
        if self.head is None:
            return False

        if self.head.title == title:
            self.head = self.head.next
            self.size -= 1
            return True

        current = self.head
        while current.next is not None:
            if current.next.title == title:
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next

        return False

    def get_all_tasks(self) -> list:
        tasks = []
        current = self.head
        while current is not None:
            tasks.append(current)
            current = current.next
        return tasks

    def is_empty(self) -> bool:
        return self.head is None

    def count_by_status(self, status: str) -> int:
        count = 0
        current = self.head
        while current is not None:
            if current.status == status:
                count += 1
            current = current.next
        return count
