from typing import List, Dict
from src.database import insert_task, get_all_tasks

def add_task(title: str, description: str) -> Dict[str, any]:
    """Add a new task with validation."""
    if not title or not title.strip():
        return {'success': False, 'error': 'Title cannot be empty'}
    
    title = title.strip()
    description = description.strip() if description else ''
    
    try:
        task_id = insert_task(title, description)
        return {'success': True, 'task_id': task_id, 'message': f'Task #{task_id} added successfully'}
    except Exception as e:
        return {'success': False, 'error': f'Failed to add task: {str(e)}'}

def list_tasks() -> Dict[str, any]:
    """Retrieve and format all tasks."""
    try:
        tasks = get_all_tasks()
        if not tasks:
            return {'success': True, 'tasks': [], 'message': 'No tasks found'}
        
        formatted_tasks = []
        for task_id, title, description, created_at in tasks:
            formatted_tasks.append({
                'id': task_id,
                'title': title,
                'description': description,
                'created_at': created_at
            })
        
        return {'success': True, 'tasks': formatted_tasks, 'count': len(formatted_tasks)}
    except Exception as e:
        return {'success': False, 'error': f'Failed to retrieve tasks: {str(e)}'}
