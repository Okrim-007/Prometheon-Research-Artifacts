from typing import List, Tuple
from src.database import insert_task, get_all_tasks

def add_task(title: str) -> bool:
    """Add a new task with validation. Returns True if successful."""
    if not title or not title.strip():
        print("Error: Task title cannot be empty.")
        return False
    
    title = title.strip()
    if len(title) > 200:
        print("Error: Task title cannot exceed 200 characters.")
        return False
    
    try:
        task_id = insert_task(title)
        print(f"Task added successfully with ID: {task_id}")
        return True
    except Exception as e:
        print(f"Error adding task: {e}")
        return False

def list_tasks() -> None:
    """Retrieve and display all tasks in a formatted manner."""
    try:
        tasks = get_all_tasks()
        
        if not tasks:
            print("\nNo tasks found.")
            return
        
        print(f"\nTotal tasks: {len(tasks)}")
        print("-" * 80)
        print(f"{'ID':<6} {'Title':<50} {'Created At':<23}")
        print("-" * 80)
        
        for task_id, title, created_at in tasks:
            # Format datetime for display
            display_time = created_at[:19].replace('T', ' ')
            # Truncate title if too long
            display_title = title[:47] + '...' if len(title) > 50 else title
            print(f"{task_id:<6} {display_title:<50} {display_time:<23}")
        
        print("-" * 80)
    except Exception as e:
        print(f"Error listing tasks: {e}")
