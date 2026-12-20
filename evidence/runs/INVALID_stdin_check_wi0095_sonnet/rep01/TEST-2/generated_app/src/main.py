import sys
from src.database import initialize_database
from src.task_manager import add_task, list_tasks

def display_menu():
    """Display the main menu options."""
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Exit")
    print("====================")

def handle_add_task():
    """Handle the add task flow."""
    print("\n--- Add New Task ---")
    title = input("Enter task title: ")
    result = add_task(title)
    print(f"\n{result['message']}")

def handle_list_tasks():
    """Handle the list tasks flow."""
    print("\n--- Task List ---")
    result = list_tasks()
    
    if result['success'] and result['tasks']:
        print(f"\n{result['message']}\n")
        for task in result['tasks']:
            print(f"ID: {task['id']}")
            print(f"Title: {task['title']}")
            print(f"Created: {task['created_at']}")
            print("-" * 40)
    else:
        print(f"\n{result['message']}")

def main():
    """Main application entry point."""
    initialize_database()
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            handle_add_task()
        elif choice == "2":
            handle_list_tasks()
        elif choice == "3":
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
