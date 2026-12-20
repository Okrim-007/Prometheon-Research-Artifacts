from datetime import datetime
from src.models import Task
from src.persistence import init_db, add_task, list_tasks


def validate_task_description(description: str) -> bool:
    return bool(description and description.strip())


def create_task(description: str) -> Task | None:
    if not validate_task_description(description):
        return None
    task = Task(id=None, description=description.strip(), created_at=datetime.now())
    return add_task(task)


def get_all_tasks() -> list[Task]:
    return list_tasks()
