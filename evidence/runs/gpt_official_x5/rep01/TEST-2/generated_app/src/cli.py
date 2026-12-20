import sys
from src.business_logic import create_task, list_tasks

def main() -> None:
    args = sys.argv[1:]
    if not args:
        print('Usage:')
        print('  python cli.py add "task description"')
        print('  python cli.py list')
        sys.exit(1)

    command = args[0].lower()

    if command == 'add':
        if len(args) < 2:
            print('Error: Missing task description.')
            sys.exit(1)
        description = args[1]
        task = create_task(description)
        if task is None:
            print('Error: Invalid task description.')
            sys.exit(1)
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
