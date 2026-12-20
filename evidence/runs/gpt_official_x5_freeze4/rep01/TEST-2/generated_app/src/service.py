from typing import List
from src.models import Task
from src.repository import TaskRepository

class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def add_task(self, title: str, description: str) -> Task:
        title = title.strip()
        description = description.strip()
        if not title:
            raise ValueError('Title cannot be empty')
        if not description:
            raise ValueError('Description cannot be empty')
        task = Task(id=None, title=title, description=description)
        return self.repository.add(task)

    def list_tasks(self) -> List[Task]:
        return self.repository.list_all()
