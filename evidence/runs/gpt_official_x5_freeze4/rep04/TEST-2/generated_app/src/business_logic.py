from datetime import datetime
import src.persistence as persistence


def add_task(description: str) -> bool:
    description = description.strip()
    if not description:
        return False
    created_at = datetime.utcnow().isoformat() + 'Z'
    persistence.insert_task(description, created_at)
    return True


def list_tasks() -> list[dict[str, str]]:
    raw_tasks = persistence.fetch_all_tasks()
    tasks = []
    for task_id, description, created_at in raw_tasks:
        tasks.append({
            'id': str(task_id),
            'description': description,
            'created_at': created_at
        })
    return tasks
