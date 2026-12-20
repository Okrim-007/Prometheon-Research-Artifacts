from typing import List
from src.entities.task import Task
import json
import os

class TaskStorage:
    def __init__(self, storage_file: str = 'tasks.json'):
        self.storage_file = storage_file
        self._tasks: List[Task] = []
        self._load()

    def _load(self) -> None:
        if os.path.exists(self.storage_file):
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                try:
                    data = json.load(f)
                    self._tasks = [Task(**item) for item in data]
                except json.JSONDecodeError:
                    self._tasks = []
        else:
            self._tasks = []

    def _save(self) -> None:
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump([task.__dict__ for task in self._tasks], f, indent=2)

    def add_task(self, task: Task) -> None:
        self._tasks.append(task)
        self._save()

    def list_tasks(self) -> List[Task]:
        return list(self._tasks)
