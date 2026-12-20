from src.database import init_database
from src.task_manager import add_task, list_tasks

def display_menu() -> None:
    """Display main menu options."""
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Exit")
    print("====================")

def main() -> None:
    """Main application loop."""
    init_database()
    print("Task Manager Started")
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == "1":
            add_task()
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
