from typing import List
from src.models import Task
from src.persistence import TaskRepository

class TaskManager:
    def __init__(self, repository: TaskRepository):
        self._repository = repository

    def add_task(self, title: str, description: str | None = None) -> Task:
        return self._repository.add_task(title, description)

    def list_tasks(self) -> List[Task]:
        return self._repository.list_tasks()
