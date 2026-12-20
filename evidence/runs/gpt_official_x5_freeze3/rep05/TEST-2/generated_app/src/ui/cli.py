import sys
from src.persistence.storage import TaskStorage
from src.business.task_manager import TaskManager

def main() -> None:
    storage = TaskStorage()
    manager = TaskManager(storage)

    def print_help() -> None:
        print("Commands:")
        print("  add <description>  - Add a new task")
        print("  list               - List all tasks")
        print("  help               - Show this help message")
        print("  exit               - Exit the program")

    print("Task Manager CLI")
    print_help()

    while True:
        try:
            command = input('> ').strip()
        except EOFError:
            print()
            break

        if not command:
            continue

        parts = command.split(maxsplit=1)
        cmd = parts[0].lower()

        if cmd == 'add':
            if len(parts) < 2 or not parts[1].strip():
                print("Error: Task description is required.")
                continue
            description = parts[1].strip()
            task = manager.add_task(description)
            print(f"Added task #{task.id}: {task.description}")

        elif cmd == 'list':
            tasks = manager.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                for task in tasks:
                    print(f"#{task.id}: {task.description}")

        elif cmd == 'help':
            print_help()

        elif cmd == 'exit':
            break

        else:
            print(f"Unknown command: {cmd}")

if __name__ == '__main__':
    main()
