import sys
from src.business_logic import add_new_task, get_all_tasks
from src.persistence import init_db

def main() -> None:
    init_db()
    args = sys.argv[1:]
    if not args:
        print("Usage:\n  add <description>  - Add a new task\n  list               - List all tasks")
        return
    command = args[0].lower()
    if command == "add":
        if len(args) < 2:
            print("Error: Missing task description for 'add' command.")
            return
        description = " ".join(args[1:])
        try:
            task = add_new_task(description)
            print(f"Task added with ID {task.id}.")
        except ValueError as e:
            print(f"Error: {e}")
    elif command == "list":
        tasks = get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return
        for task in tasks:
            print(f"[{task.id}] {task.description} (created at {task.created_at.isoformat()})")
    else:
        print(f"Unknown command: {command}")
        print("Usage:\n  add <description>  - Add a new task\n  list               - List all tasks")


if __name__ == "__main__":
    main()
