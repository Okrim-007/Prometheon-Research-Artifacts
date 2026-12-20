import sys
from src.taskstore import TaskStore, Task

def display_menu() -> None:
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Mark Task Complete")
    print("4. Delete Task")
    print("5. Exit")
    print("==================")

def add_task_flow(store: TaskStore) -> None:
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()
    if not title:
        print("Error: Title cannot be empty.")
        return
    description = input("Enter task description: ").strip()
    if not description:
        print("Error: Description cannot be empty.")
        return
    task = store.add_task(title, description)
    print(f"Task added successfully (ID: {task.id})")

def list_tasks_flow(store: TaskStore) -> None:
    print("\n--- Task List ---")
    tasks = store.list_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        status = "[DONE]" if task.completed else "[TODO]"
        print(f"{status} ID: {task.id} | {task.title}")
        print(f"   Description: {task.description}")
        print(f"   Created: {task.created_at}")
        print()

def mark_complete_flow(store: TaskStore) -> None:
    print("\n--- Mark Task Complete ---")
    try:
        task_id = int(input("Enter task ID: ").strip())
    except ValueError:
        print("Error: Invalid task ID.")
        return
    if store.mark_completed(task_id):
        print(f"Task {task_id} marked as complete.")
    else:
        print(f"Error: Task {task_id} not found.")

def delete_task_flow(store: TaskStore) -> None:
    print("\n--- Delete Task ---")
    try:
        task_id = int(input("Enter task ID: ").strip())
    except ValueError:
        print("Error: Invalid task ID.")
        return
    if store.delete_task(task_id):
        print(f"Task {task_id} deleted.")
    else:
        print(f"Error: Task {task_id} not found.")

def run_application() -> None:
    store = TaskStore("tasks.db")
    try:
        while True:
            display_menu()
            choice = input("Select an option (1-5): ").strip()
            if choice == "1":
                add_task_flow(store)
            elif choice == "2":
                list_tasks_flow(store)
            elif choice == "3":
                mark_complete_flow(store)
            elif choice == "4":
                delete_task_flow(store)
            elif choice == "5":
                print("\nExiting Task Manager. Goodbye!")
                break
            else:
                print("Error: Invalid option. Please select 1-5.")
    finally:
        store.close()
