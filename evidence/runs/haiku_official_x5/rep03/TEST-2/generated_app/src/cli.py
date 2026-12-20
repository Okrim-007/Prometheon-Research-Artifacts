from src.task_manager import TaskManager

def run_cli():
    manager = TaskManager()
    
    while True:
        print("\n=== Task Manager ===")
        print("1. Add task")
        print("2. List tasks")
        print("3. Mark task completed")
        print("4. Delete task")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            title = input("Enter task title: ").strip()
            if title:
                description = input("Enter task description (optional): ").strip()
                task = manager.add_task(title, description)
                print(f"\nTask added with ID {task.id}")
            else:
                print("\nTitle cannot be empty.")
        
        elif choice == "2":
            tasks = manager.list_tasks()
            if tasks:
                print("\n=== Tasks ===")
                for task in tasks:
                    status = "[DONE]" if task.completed else "[TODO]"
                    print(f"ID {task.id}: {status} {task.title}")
                    if task.description:
                        print(f"         {task.description}")
                    print(f"         Created: {task.created_at}")
            else:
                print("\nNo tasks found.")
        
        elif choice == "3":
            try:
                task_id = int(input("Enter task ID to mark completed: ").strip())
                if manager.mark_completed(task_id):
                    print(f"\nTask {task_id} marked as completed.")
                else:
                    print(f"\nTask {task_id} not found.")
            except ValueError:
                print("\nInvalid task ID.")
        
        elif choice == "4":
            try:
                task_id = int(input("Enter task ID to delete: ").strip())
                if manager.delete_task(task_id):
                    print(f"\nTask {task_id} deleted.")
                else:
                    print(f"\nTask {task_id} not found.")
            except ValueError:
                print("\nInvalid task ID.")
        
        elif choice == "5":
            manager.close()
            print("\nGoodbye!")
            break
        
        else:
            print("\nInvalid option. Please select 1-5.")
