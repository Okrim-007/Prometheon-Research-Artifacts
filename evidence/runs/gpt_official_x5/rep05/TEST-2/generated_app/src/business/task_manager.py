from datetime import datetime
from typing import List
from src.entities.task import Task
from src.persistence.storage import TaskStorage

class TaskManager:
    def __init__(self, storage: TaskStorage):
        self.storage = storage

    def add_task(self, description: str) -> Task:
        description = description.strip()
        if not description:
            raise ValueError('Task description cannot be empty')
        now = datetime.utcnow()
        # id is assigned by storage
        task = Task(id=0, description=description, created_at=now)
        return self.storage.add_task(task)

    def list_tasks(self) -> List[Task]:
        return self.storage.list_tasks()
