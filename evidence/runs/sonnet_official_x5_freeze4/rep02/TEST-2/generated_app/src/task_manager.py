import datetime
from src.database import insert_task, get_all_tasks

def add_task(title: str) -> bool:
    """Add a new task with validation.
    
    Args:
        title: The task title to add
        
    Returns:
        True if task was added successfully, False if validation failed
    """
    title = title.strip()
    if not title:
        print("Error: Task title cannot be empty.")
        return False
    
    created_at = datetime.datetime.now().isoformat()
    insert_task(title, created_at)
    print(f"Task added successfully: '{title}'")
    return True

def list_tasks() -> None:
    """Display all tasks in a formatted list."""
    tasks = get_all_tasks()
    
    if not tasks:
        print("\nNo tasks found. Your task list is empty.")
        return
    
    print(f"\n{'ID':<5} {'Title':<40} {'Created At':<25}")
    print("-" * 70)
    for task_id, title, created_at in tasks:
        print(f"{task_id:<5} {title:<40} {created_at:<25}")
    print(f"\nTotal tasks: {len(tasks)}")
