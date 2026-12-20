import src.task_manager as task_manager
import src.database as database

def display_menu() -> None:
    """Display the main menu options."""
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Exit")
    print("====================")

def main() -> None:
    """Main application loop."""
    database.initialize_database()
    print("Task Manager started.")
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            task_manager.add_task()
        elif choice == '2':
            task_manager.list_tasks()
        elif choice == '3':
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == '__main__':
    main()
