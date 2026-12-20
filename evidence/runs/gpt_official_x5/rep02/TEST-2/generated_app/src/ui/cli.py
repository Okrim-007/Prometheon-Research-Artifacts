import sys
from src.business.task_service import add_task, list_tasks
from src.persistence.task_repository import initialize_database

def main() -> None:
    initialize_database()
    args = sys.argv[1:]
    if not args:
        print('Usage:')
        print('  python -m src.ui.cli add "task description"')
        print('  python -m src.ui.cli list')
        return

    command = args[0].lower()

    if command == 'add':
        if len(args) < 2:
            print('Error: Missing task description for add command.')
            return
        description = ' '.join(args[1:])
        try:
            task = add_task(description)
            print(f'Task added with ID {task.id}')
        except ValueError as e:
            print(f'Error: {e}')
    elif command == 'list':
        tasks = list_tasks()
        if not tasks:
            print('No tasks found.')
            return
        for task in tasks:
            created_str = task.created_at.strftime('%Y-%m-%d %H:%M:%S')
            print(f'{task.id}: {task.description} (created at {created_str})')
    else:
        print(f'Unknown command: {command}')
        print('Available commands: add, list')
