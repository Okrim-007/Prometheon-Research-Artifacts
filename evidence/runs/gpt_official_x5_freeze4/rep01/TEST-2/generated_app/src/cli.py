import sys
from src.repository import TaskRepository
from src.service import TaskService

def main():
    repository = TaskRepository()
    service = TaskService(repository)

    def print_usage():
        print('Usage:')
        print('  python cli.py add "title" "description"')
        print('  python cli.py list')

    args = sys.argv[1:]
    if not args:
        print_usage()
        return

    command = args[0].lower()

    if command == 'add':
        if len(args) != 3:
            print('Error: add command requires title and description')
            print_usage()
            return
        title = args[1]
        description = args[2]
        try:
            task = service.add_task(title, description)
            print(f'Task added with ID {task.id}')
        except ValueError as e:
            print(f'Error: {e}')
    elif command == 'list':
        tasks = service.list_tasks()
        if not tasks:
            print('No tasks found.')
            return
        for task in tasks:
            print(f'[{task.id}] {task.title}: {task.description}')
    else:
        print(f'Unknown command: {command}')
        print_usage()

if __name__ == '__main__':
    main()
