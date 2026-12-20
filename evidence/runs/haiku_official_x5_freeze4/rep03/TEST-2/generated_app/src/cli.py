from src.task_store import TaskStore

def run_application() -> None:
    store = TaskStore()
    store.connect()
    store.initialize()
    
    while True:
        print("\n=== Task Manager ===")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task Complete")
        print("4. Exit")
        choice = input("\nSelect an option (1-4): ").strip()
        
        if choice == "1":
            add_task_flow(store)
        elif choice == "2":
            list_tasks_flow(store)
        elif choice == "3":
            mark_complete_flow(store)
        elif choice == "4":
            print("Goodbye!")
            store.close()
            break
        else:
            print("Invalid option. Please try again.")

def add_task_flow(store: TaskStore) -> None:
    print("\n--- Add New Task ---")
    title = input("Task title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    description = input("Task description (optional): ").strip()
    task = store.insert_task(title, description)
    print(f"Task created with ID {task.id}")

def list_tasks_flow(store: TaskStore) -> None:
    print("\n--- Tasks ---")
    tasks = store.get_all_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        status = "[DONE]" if task.completed else "[TODO]"
        print(f"{status} ID {task.id}: {task.title}")
        if task.description:
            print(f"         {task.description}")
        print(f"         Created: {task.created_at}")

def mark_complete_flow(store: TaskStore) -> None:
    print("\n--- Mark Task Complete ---")
    tasks = store.get_all_tasks()
    if not tasks:
        print("No tasks found.")
        return
    try:
        task_id = int(input("Enter task ID to mark complete: ").strip())
        if any(t.id == task_id for t in tasks):
            store.mark_completed(task_id)
            print(f"Task {task_id} marked as complete.")
        else:
            print("Task ID not found.")
    except ValueError:
        print("Invalid task ID.")
