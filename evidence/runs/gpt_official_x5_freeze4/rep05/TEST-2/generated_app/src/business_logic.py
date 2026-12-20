from datetime import datetime
from typing import List
from src.models import Task
from src.persistence import init_db, add_task, list_tasks


def create_task(description: str) -> Task:
    if not description or not description.strip():
        raise ValueError('Task description cannot be empty or whitespace')
    created_at = datetime.now()
    created_at_iso = created_at.isoformat()
    task_id = add_task(description.strip(), created_at_iso)
    return Task(id=task_id, description=description.strip(), created_at=created_at)


def get_all_tasks() -> List[Task]:
    return list_tasks()


# Initialize DB on import
init_db()
