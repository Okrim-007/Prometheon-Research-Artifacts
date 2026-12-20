from datetime import datetime
from src.database import insert_task, get_all_tasks

def add_task(title):
    """Add a new task with validation."""
    title = title.strip()
    if not title:
        print("Error: Task title cannot be empty.")
        return False
    
    created_at = datetime.now().isoformat()
    insert_task(title, created_at)
    print(f"Task added successfully: '{title}'")
    return True

def list_tasks():
    """List all tasks with formatting."""
    tasks = get_all_tasks()
    
    if not tasks:
        print("No tasks found. Your task list is empty.")
        return
    
    print("\n=== Task List ===")
    for task_id, title, created_at in tasks:
        print(f"ID: {task_id} | Title: {title} | Created: {created_at}")
    print(f"\nTotal tasks: {len(tasks)}")
