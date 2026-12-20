from src.database import insert_task, get_all_tasks
from datetime import datetime

def add_task(title: str) -> dict:
    """Add a new task with validation and return result."""
    title = title.strip()
    if not title:
        return {"success": False, "message": "Task title cannot be empty."}
    
    if len(title) > 200:
        return {"success": False, "message": "Task title too long (max 200 characters)."}
    
    try:
        task_id = insert_task(title)
        return {
            "success": True,
            "message": f"Task added successfully with ID {task_id}.",
            "task_id": task_id
        }
    except Exception as e:
        return {"success": False, "message": f"Error adding task: {str(e)}"}

def list_tasks() -> dict:
    """Retrieve and format all tasks for display."""
    try:
        tasks = get_all_tasks()
        if not tasks:
            return {
                "success": True,
                "tasks": [],
                "message": "No tasks found."
            }
        
        formatted_tasks = []
        for task_id, title, created_at in tasks:
            try:
                dt = datetime.fromisoformat(created_at)
                formatted_date = dt.strftime("%Y-%m-%d %H:%M:%S")
            except:
                formatted_date = created_at
            
            formatted_tasks.append({
                "id": task_id,
                "title": title,
                "created_at": formatted_date
            })
        
        return {
            "success": True,
            "tasks": formatted_tasks,
            "message": f"Found {len(formatted_tasks)} task(s)."
        }
    except Exception as e:
        return {"success": False, "tasks": [], "message": f"Error retrieving tasks: {str(e)}"}
