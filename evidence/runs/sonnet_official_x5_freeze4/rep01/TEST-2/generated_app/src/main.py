import sys
import src.database as database
import src.task_manager as task_manager

def display_menu() -> None:
    """Display the main menu options."""
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Exit")
    print("="*20)

def handle_add_task() -> None:
    """Handle the add task flow."""
    print("\n--- Add New Task ---")
    title = input("Enter task title: ")
    success, message = task_manager.add_task(title)
    print(message)

def handle_list_tasks() -> None:
    """Handle the list tasks flow."""
    print("\n--- Task List ---")
    success, message, tasks = task_manager.list_tasks()
    print(message)
    if success and tasks:
        print()
        for task_id, title, created_at in tasks:
            print(f"[{task_id}] {title}")
            print(f"    Created: {created_at}")

def main() -> None:
    """Main application entry point."""
    try:
        database.initialize_database()
    except Exception as e:
        print(f"Failed to initialize database: {e}")
        sys.exit(1)
    
    while True:
        display_menu()
        choice = input("Select option (1-3): ").strip()
        
        if choice == "1":
            handle_add_task()
        elif choice == "2":
            handle_list_tasks()
        elif choice == "3":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid option. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()