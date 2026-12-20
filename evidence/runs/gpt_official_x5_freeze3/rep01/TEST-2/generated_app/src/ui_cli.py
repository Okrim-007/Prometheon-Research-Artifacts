from src.business_logic import add_task, list_tasks


def main() -> None:
    print('Task Manager CLI')
    print('Commands: add <description>, list, exit')

    while True:
        try:
            command = input('> ').strip()
            if not command:
                continue

            if command == 'exit':
                print('Exiting.')
                break

            if command == 'list':
                tasks = list_tasks()
                if not tasks:
                    print('No tasks found.')
                else:
                    for task in tasks:
                        print(f'{task.id}: {task.description}')
                continue

            if command.startswith('add '):
                description = command[4:].strip()
                if not description:
                    print('Error: Task description cannot be empty.')
                    continue
                task = add_task(description)
                print(f'Task added with ID {task.id}.')
                continue

            print('Unknown command. Use add <description>, list, or exit.')

        except Exception as e:
            print(f'Error: {e}')


if __name__ == '__main__':
    main()
