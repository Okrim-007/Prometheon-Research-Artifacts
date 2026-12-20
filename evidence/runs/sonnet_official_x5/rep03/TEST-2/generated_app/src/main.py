import sys
from src.database import initialize_database
from src.task_service import add_task, list_tasks

def display_menu():
    """Display the main menu options."""
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Exit")
    print("="*20)

def handle_add_task():
    """Handle the add task flow."""
    print("\n--- Add New Task ---")
    title = input("Enter task title: ")
    description = input("Enter task description (optional): ")
    
    result = add_task(title, description)
    if result['success']:
        print(f"✓ {result['message']}")
    else:
        print(f"✗ Error: {result['error']}")

def handle_list_tasks():
    """Handle the list tasks flow."""
    print("\n--- All Tasks ---")
    result = list_tasks()
    
    if not result['success']:
        print(f"✗ Error: {result['error']}")
        return
    
    if not result['tasks']:
        print(result['message'])
        return
    
    print(f"Found {result['count']} task(s):\n")
    for task in result['tasks']:
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        if task['description']:
            print(f"Description: {task['description']}")
        print(f"Created: {task['created_at']}")
        print("-" * 40)

def main():
    """Application entry point."""
    print("Initializing Task Manager...")
    initialize_database()
    print("Database initialized.")
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            handle_add_task()
        elif choice == '2':
            handle_list_tasks()
        elif choice == '3':
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print("\n✗ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == '__main__':
    main()
