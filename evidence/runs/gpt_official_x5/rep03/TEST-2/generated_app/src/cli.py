import sys
from src.storage import init_db, add_task, list_tasks

def main() -> None:
    init_db()
    args = sys.argv[1:]
    if not args:
        print('Usage:')
        print('  Add a task: python cli.py add "task description"')
        print('  List tasks: python cli.py list')
        sys.exit(1)

    command = args[0].lower()

    if command == 'add':
        if len(args) < 2 or not args[1].strip():
            print('Error: Task description is required for add command.')
            sys.exit(1)
        description = args[1].strip()
        task = add_task(description)
        print(f'Task added with ID {task.id}')

    elif command == 'list':
        tasks = list_tasks()
        if not tasks:
            print('No tasks found.')
            return
        for task in tasks:
            print(f'{task.id}: {task.description} (created at {task.created_at.isoformat()})')

    else:
        print(f'Unknown command: {command}')
        print('Available commands: add, list')
        sys.exit(1)
