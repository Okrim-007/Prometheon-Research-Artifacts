from src.task_manager import TaskManager

def run_cli():
    manager = TaskManager()
    
    while True:
        print("\n=== Task Manager ===")
        print("1. Add task")
        print("2. List tasks")
        print("3. Mark task complete")
        print("4. Delete task")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            title = input("Enter task title: ").strip()
            if not title:
                print("Title cannot be empty.")
                continue
            description = input("Enter task description (optional): ").strip()
            task = manager.add_task(title, description)
            print(f"Task added with ID {task.id}")
        
        elif choice == "2":
            tasks = manager.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\n--- Tasks ---")
                for task in tasks:
                    status = "[X]" if task.completed else "[ ]"
                    print(f"{status} ID {task.id}: {task.title}")
                    if task.description:
                        print(f"    Description: {task.description}")
                    print(f"    Created: {task.created_at}")
        
        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to mark complete: ").strip())
                if manager.mark_complete(task_id):
                    print(f"Task {task_id} marked as complete.")
                else:
                    print(f"Task {task_id} not found.")
            except ValueError:
                print("Invalid task ID.")
        
        elif choice == "4":
            try:
                task_id = int(input("Enter task ID to delete: ").strip())
                if manager.delete_task(task_id):
                    print(f"Task {task_id} deleted.")
                else:
                    print(f"Task {task_id} not found.")
            except ValueError:
                print("Invalid task ID.")
        
        elif choice == "5":
            print("Exiting...")
            manager.close()
            break
        
        else:
            print("Invalid option. Please select 1-5.")
