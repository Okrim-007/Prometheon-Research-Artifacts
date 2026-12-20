from typing import List, Tuple
import src.database as database

def add_task() -> None:
    """Prompt user for task description and add it to the database."""
    description = input("Enter task description: ").strip()
    
    if not description:
        print("Error: Task description cannot be empty.")
        return
    
    task_id = database.insert_task(description)
    print(f"Task added successfully with ID: {task_id}")

def list_tasks() -> None:
    """Retrieve and display all tasks from the database."""
    tasks = database.get_all_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    print("\nAll Tasks:")
    print("-" * 60)
    for task_id, description, created_at in tasks:
        print(f"ID: {task_id}")
        print(f"Description: {description}")
        print(f"Created: {created_at}")
        print("-" * 60)
