import sys
from src.database import Database
from src.task_manager import TaskManager


def display_menu():
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Exit")
    print("====================")


def main():
    db = Database()
    task_manager = TaskManager(db)

    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            if task_manager.add_task(title):
                print("Task added successfully!")
            else:
                print("Error: Task title cannot be empty.")

        elif choice == "2":
            tasks = task_manager.list_tasks()
            if not tasks:
                print("\nNo tasks found.")
            else:
                print("\n=== Tasks ===")
                for task in tasks:
                    print(f"ID: {task['id']} | Title: {task['title']} | Created: {task['created_at']}")

        elif choice == "3":
            print("Goodbye!")
            sys.exit(0)

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
