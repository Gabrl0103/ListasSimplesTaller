from models.task_list import TaskList


class TaskController:
    def __init__(self):
        self.task_list = TaskList()
        self._load_initial_tasks()

    def _load_initial_tasks(self):
        initial_tasks = [
            ("Recepcionar nuevo lote de camisetas", "Alta"),
            ("Organizar vitrina de jeans", "Media"),
            ("Atender cliente VIP", "Critica"),
            ("Reabastecer tallas pequenas", "Media"),
        ]
        for title, priority in initial_tasks:
            self.task_list.add_task(title, priority)

    def add_task(self, title: str, priority: str) -> tuple:
        if not title.strip():
            return False, "El nombre de la tarea no puede estar vacio."
        if priority not in ["Critica", "Alta", "Media", "Baja"]:
            return False, "Prioridad no valida."

        all_tasks = self.task_list.get_all_tasks()
        for task in all_tasks:
            if task.title.lower() == title.strip().lower():
                return False, "Ya existe una tarea con ese nombre."

        self.task_list.add_task(title.strip(), priority)
        return True, "Tarea agregada correctamente."

    def complete_task(self, title: str) -> tuple:
        result = self.task_list.complete_task(title)
        if result:
            return True, "Tarea marcada como completada."
        return False, "No se encontro la tarea."

    def delete_task(self, title: str) -> tuple:
        result = self.task_list.delete_task(title)
        if result:
            return True, "Tarea eliminada correctamente."
        return False, "No se encontro la tarea."

    def get_all_tasks(self) -> list:
        return self.task_list.get_all_tasks()

    def get_stats(self) -> dict:
        return {
            "total": self.task_list.size,
            "pendientes": self.task_list.count_by_status("Pendiente"),
            "completadas": self.task_list.count_by_status("Completada"),
        }

