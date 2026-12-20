from datetime import datetime
from typing import List
from src.persistence.task_repository import insert_task, fetch_all_tasks, initialize_database
from src.entities.task import Task


def add_task(description: str) -> Task:
    description = description.strip()
    if not description:
        raise ValueError('Task description cannot be empty')
    now = datetime.now()
    task = Task(id=None, description=description, created_at=now)
    return insert_task(task)


def list_tasks() -> List[Task]:
    return fetch_all_tasks()
