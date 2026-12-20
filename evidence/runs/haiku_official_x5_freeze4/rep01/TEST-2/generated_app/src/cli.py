from src.taskstore import TaskStore

def run_application():
    store = TaskStore()
    
    try:
        while True:
            print("\n=== Task Manager ===")
            print("1. Add Task")
            print("2. List Tasks")
            print("3. Mark Task Complete")
            print("4. Exit")
            choice = input("\nSelect option (1-4): ").strip()
            
            if choice == "1":
                title = input("Enter task title: ").strip()
                if not title:
                    print("Title cannot be empty.")
                    continue
                description = input("Enter task description (optional): ").strip()
                task = store.add_task(title, description)
                print(f"Task added with ID {task.id}")
            
            elif choice == "2":
                tasks = store.list_tasks()
                if not tasks:
                    print("No tasks found.")
                else:
                    print("\n--- Tasks ---")
                    for task in tasks:
                        status = "[DONE]" if task.completed else "[TODO]"
                        print(f"{status} ID {task.id}: {task.title}")
                        if task.description:
                            print(f"   Description: {task.description}")
                        print(f"   Created: {task.created_at}")
            
            elif choice == "3":
                try:
                    task_id = int(input("Enter task ID to mark complete: ").strip())
                    if store.mark_completed(task_id):
                        print(f"Task {task_id} marked as complete.")
                    else:
                        print(f"Task {task_id} not found.")
                except ValueError:
                    print("Invalid task ID.")
            
            elif choice == "4":
                print("Exiting...")
                break
            
            else:
                print("Invalid option. Please select 1-4.")
    
    finally:
        store.close()
