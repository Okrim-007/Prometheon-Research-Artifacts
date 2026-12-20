import sys
from src.persistence.storage import TaskStorage
from src.business.task_manager import TaskManager

def main():
    storage = TaskStorage()
    manager = TaskManager(storage)

    print('Simple Task Manager CLI')
    print('Commands: add <description>, list, exit')

    try:
        while True:
            command = input('> ').strip()
            if not command:
                continue
            if command == 'exit':
                print('Exiting...')
                break
            elif command == 'list':
                tasks = manager.list_tasks()
                if not tasks:
                    print('No tasks found.')
                else:
                    for task in tasks:
                        print(f'{task.id}: {task.description} (created at {task.created_at.isoformat()})')
            elif command.startswith('add '):
                description = command[4:].strip()
                try:
                    task = manager.add_task(description)
                    print(f'Task added with id {task.id}')
                except ValueError as e:
                    print(f'Error: {e}')
            else:
                print('Unknown command. Use add <description>, list, or exit.')
    except (KeyboardInterrupt, EOFError):
        print('\nExiting...')
    finally:
        storage.close()

if __name__ == '__main__':
    main()
