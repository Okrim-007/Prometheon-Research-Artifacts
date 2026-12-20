import sys
import src.database as database
import src.task_manager as task_manager

def display_menu() -> None:
    """Display the main menu options."""
    print("\n" + "=" * 40)
    print("Task Manager")
    print("=" * 40)
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Exit")
    print("=" * 40)

def handle_add_task() -> None:
    """Handle the add task flow."""
    print("\nAdd New Task")
    print("-" * 40)
    title = input("Enter task title: ")
    task_manager.add_task(title)

def handle_list_tasks() -> None:
    """Handle the list tasks flow."""
    task_manager.list_tasks()

def main() -> None:
    """Main application entry point."""
    # Initialize database on startup
    try:
        database.initialize_database()
    except Exception as e:
        print(f"Fatal error: Could not initialize database: {e}")
        sys.exit(1)
    
    print("Welcome to Task Manager!")
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            handle_add_task()
        elif choice == "2":
            handle_list_tasks()
        elif choice == "3":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
