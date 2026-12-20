from typing import List, Tuple
import src.persistence as persistence


def add_task(description: str) -> None:
    description = description.strip()
    if not description:
        raise ValueError('Task description cannot be empty.')
    persistence.insert_task(description)


def list_tasks() -> List[Tuple[int, str]]:
    return persistence.fetch_all_tasks()
