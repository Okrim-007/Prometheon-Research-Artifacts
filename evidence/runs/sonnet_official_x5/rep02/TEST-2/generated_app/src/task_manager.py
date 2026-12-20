from src.database import insert_task, get_all_tasks

def add_task() -> None:
    """Handle add task flow with validation."""
    title = input("Enter task title: ").strip()
    if not title:
        print("Error: Task title cannot be empty.")
        return
    task_id = insert_task(title)
    print(f"Task added successfully with ID: {task_id}")

def list_tasks() -> None:
    """Handle list tasks flow with formatted output."""
    tasks = get_all_tasks()
    if not tasks:
        print("No tasks found.")
        return
    print("\nTasks:")
    print("-" * 60)
    for task_id, title, created_at in tasks:
        print(f"ID: {task_id} | {title} | Created: {created_at}")
    print("-" * 60)
