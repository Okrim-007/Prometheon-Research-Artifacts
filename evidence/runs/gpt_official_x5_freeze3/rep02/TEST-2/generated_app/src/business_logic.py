from datetime import datetime
from typing import List
from src.models import Task
from src.persistence import init_db, add_task as persist_add_task, get_all_tasks


def add_task(description: str) -> Task:
    description = description.strip()
    if not description:
        raise ValueError('Task description cannot be empty')
    created_at = datetime.now()
    return persist_add_task(description, created_at)


def list_tasks() -> List[Task]:
    return get_all_tasks()

# Initialize DB on import
init_db()
