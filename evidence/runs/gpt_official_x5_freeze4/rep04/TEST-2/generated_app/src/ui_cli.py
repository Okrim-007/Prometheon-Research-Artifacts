import sys
import src.business_logic as business_logic
import src.persistence as persistence


def main() -> None:
    persistence.initialize_database()

    print('Task Manager CLI')
    print('Commands: add, list, exit')

    while True:
        try:
            command = input('> ').strip().lower()
        except EOFError:
            print('\nExiting.')
            break

        if command == 'add':
            description = input('Enter task description: ').strip()
            if business_logic.add_task(description):
                print('Task added.')
            else:
                print('Invalid task description. Task not added.')

        elif command == 'list':
            tasks = business_logic.list_tasks()
            if not tasks:
                print('No tasks found.')
            else:
                for task in tasks:
                    print(f"[{task['id']}] {task['description']} (created at {task['created_at']})")

        elif command == 'exit':
            print('Goodbye!')
            break

        else:
            print('Unknown command. Available commands: add, list, exit')


if __name__ == '__main__':
    main()
