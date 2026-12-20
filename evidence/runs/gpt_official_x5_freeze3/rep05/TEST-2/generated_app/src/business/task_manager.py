from typing import List
from src.entities.task import Task
from src.persistence.storage import TaskStorage

class TaskManager:
    def __init__(self, storage: TaskStorage):
        self.storage = storage
        self._next_id = self._compute_next_id()

    def _compute_next_id(self) -> int:
        tasks = self.storage.list_tasks()
        if not tasks:
            return 1
        return max(task.id for task in tasks) + 1

    def add_task(self, description: str) -> Task:
        task = Task(id=self._next_id, description=description)
        self.storage.add_task(task)
        self._next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        return self.storage.list_tasks()
