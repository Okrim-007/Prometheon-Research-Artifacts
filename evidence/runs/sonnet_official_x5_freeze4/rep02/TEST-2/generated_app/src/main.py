from src.database import initialize_database
from src.task_manager import add_task, list_tasks

def display_menu() -> None:
    """Display the main menu options."""
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Exit")
    print("====================")

def main() -> None:
    """Main application entry point."""
    initialize_database()
    print("Welcome to Task Manager!")
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            title = input("Enter task title: ")
            add_task(title)
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please enter 1, 2, or 3.")

if __name__ == '__main__':
    main()
