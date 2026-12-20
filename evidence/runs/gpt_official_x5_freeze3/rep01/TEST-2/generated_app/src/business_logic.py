from typing import List
from src.entities import Task
from src.persistence import insert_task, fetch_all_tasks, initialize_database


def add_task(description: str) -> Task:
    description = description.strip()
    if not description:
        raise ValueError('Task description cannot be empty.')
    task = Task(id=None, description=description)
    return insert_task(task)


def list_tasks() -> List[Task]:
    return fetch_all_tasks()

# Initialize DB on import to ensure DB is ready
initialize_database()
