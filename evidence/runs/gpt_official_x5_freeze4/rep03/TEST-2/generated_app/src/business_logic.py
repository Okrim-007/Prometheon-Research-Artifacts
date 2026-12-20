from datetime import datetime
from typing import List
from src.models import Task
from src.persistence import init_db, add_task, list_tasks


def add_new_task(description: str) -> Task:
    description = description.strip()
    if not description:
        raise ValueError("Task description cannot be empty")
    now = datetime.now()
    task = Task(id=0, description=description, created_at=now)
    return add_task(task)


def get_all_tasks() -> List[Task]:
    return list_tasks()
