import sys
from src.task_manager import add_task, list_tasks
from src.database import initialize_database

def display_menu():
    """Display the main menu."""
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Exit")
    print("====================")

def main():
    """Main application entry point."""
    initialize_database()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            title = input("Enter task title: ")
            add_task(title)
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == '__main__':
    main()
