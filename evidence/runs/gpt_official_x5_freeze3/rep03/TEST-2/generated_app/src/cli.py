import sys
from src.business_logic import create_task, get_all_tasks
from src.persistence import init_db

def main() -> None:
    init_db()
    args = sys.argv[1:]
    if not args:
        print('Usage:')
        print('  To add a task: python cli.py add "task description"')
        print('  To list tasks: python cli.py list')
        return

    command = args[0].lower()

    if command == 'add':
        if len(args) < 2:
            print('Error: Missing task description.')
            return
        description = args[1]
        task = create_task(description)
        if task is None:
            print('Error: Invalid task description.')
        else:
            print(f'Task added with ID {task.id}')

    elif command == 'list':
        tasks = get_all_tasks()
        if not tasks:
            print('No tasks found.')
            return
        for task in tasks:
            print(f'{task.id}: {task.description} (created at {task.created_at.strftime("%Y-%m-%d %H:%M:%S")})')

    else:
        print(f'Unknown command: {command}')
        print('Available commands: add, list')


if __name__ == '__main__':
    main()
