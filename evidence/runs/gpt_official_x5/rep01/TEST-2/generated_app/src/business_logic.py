from src.models import Task
from src.persistence import init_db, add_task, get_all_tasks
from datetime import datetime


def validate_task_description(description: str) -> bool:
    if not description:
        return False
    if len(description.strip()) == 0:
        return False
    return True


def create_task(description: str) -> Task | None:
    if not validate_task_description(description):
        return None
    created_at = datetime.now()
    return add_task(description.strip(), created_at)


def list_tasks() -> list[Task]:
    return get_all_tasks()

# Initialize DB on import
init_db()
