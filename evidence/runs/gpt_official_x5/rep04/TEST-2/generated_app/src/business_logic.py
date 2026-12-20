from datetime import datetime
from typing import List
from src.models import Task
from src.persistence import init_db, add_task, list_tasks


def validate_task_description(description: str) -> bool:
    if not description:
        return False
    if len(description.strip()) == 0:
        return False
    return True


def create_task(description: str) -> Task:
    if not validate_task_description(description):
        raise ValueError('Invalid task description')
    created_at = datetime.now()
    return add_task(description, created_at)


def get_all_tasks() -> List[Task]:
    return list_tasks()
