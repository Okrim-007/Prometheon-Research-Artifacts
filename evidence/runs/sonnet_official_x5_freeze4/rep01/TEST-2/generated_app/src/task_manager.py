from typing import List, Tuple
import src.database as database

def add_task(title: str) -> Tuple[bool, str]:
    """Add a new task with validation. Returns (success, message)."""
    if not title or not title.strip():
        return False, "Task title cannot be empty"
    
    title = title.strip()
    if len(title) > 200:
        return False, "Task title cannot exceed 200 characters"
    
    try:
        task_id = database.insert_task(title)
        return True, f"Task added successfully (ID: {task_id})"
    except Exception as e:
        return False, f"Failed to add task: {str(e)}"

def list_tasks() -> Tuple[bool, str, List[Tuple[int, str, str]]]:
    """Retrieve and format all tasks. Returns (success, message, tasks)."""
    try:
        tasks = database.get_all_tasks()
        if not tasks:
            return True, "No tasks found", []
        return True, f"Found {len(tasks)} task(s)", tasks
    except Exception as e:
        return False, f"Failed to retrieve tasks: {str(e)}", []