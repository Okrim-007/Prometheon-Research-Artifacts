from typing import List, Tuple
import src.database as database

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
        task_id = database.insert_task(title)
        print(f"Task added successfully with ID: {task_id}")
        return True
    except Exception as e:
        print(f"Error adding task: {e}")
        return False

def list_tasks() -> None:
    """Retrieve and display all tasks in a formatted manner."""
    try:
        tasks = database.get_all_tasks()
        
        if not tasks:
            print("\nNo tasks found.")
            return
        
        print(f"\nTotal tasks: {len(tasks)}")
        print("=" * 80)
        
        for task_id, title, created_at in tasks:
            # Format the timestamp for better readability
            try:
                from datetime import datetime
                dt = datetime.fromisoformat(created_at)
                formatted_date = dt.strftime("%Y-%m-%d %H:%M:%S")
            except:
                formatted_date = created_at
            
            print(f"ID: {task_id}")
            print(f"Title: {title}")
            print(f"Created: {formatted_date}")
            print("-" * 80)
    
    except Exception as e:
        print(f"Error listing tasks: {e}")
