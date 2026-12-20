from datetime import datetime
from src.database import insert_task, get_all_tasks

def add_task(title: str) -> bool:
    """Add a new task with validation.
    
    Returns True if task was added successfully, False if validation failed.
    """
    title = title.strip()
    if not title:
        return False
    
    created_at = datetime.now().isoformat()
    insert_task(title, created_at)
    return True

def list_tasks() -> None:
    """Display all tasks in a formatted list."""
    tasks = get_all_tasks()
    
    if not tasks:
        print("\nNo tasks found.")
        return
    
    print("\nTasks:")
    print("-" * 60)
    for task_id, title, created_at in tasks:
        print(f"ID: {task_id}")
        print(f"Title: {title}")
        print(f"Created: {created_at}")
        print("-" * 60)
