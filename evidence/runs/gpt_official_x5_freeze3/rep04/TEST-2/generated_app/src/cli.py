import sys
from src.persistence import TaskRepository
from src.business_logic import TaskManager


def main() -> None:
    repository = TaskRepository()
    manager = TaskManager(repository)

    if len(sys.argv) < 2:
        print("Usage: cli.py add <title> [description] | list")
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: 'add' command requires at least a title argument.")
            return
        title = sys.argv[2]
        description = sys.argv[3] if len(sys.argv) > 3 else None
        task = manager.add_task(title, description)
        print(f"Added task: {task.id} - {task.title}")

    elif command == "list":
        tasks = manager.list_tasks()
        if not tasks:
            print("No tasks found.")
            return
        for task in tasks:
            desc = f": {task.description}" if task.description else ""
            print(f"{task.id}. {task.title}{desc}")

    else:
        print(f"Unknown command: {command}")
        print("Usage: cli.py add <title> [description] | list")


if __name__ == "__main__":
    main()
