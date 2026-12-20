from src.business_logic import add_task, list_tasks


def main() -> None:
    print('Simple Task Manager')
    print('===================')

    while True:
        print('\nOptions:')
        print('1. Add task')
        print('2. List tasks')
        print('3. Exit')

        choice = input('Enter choice (1-3): ').strip()

        if choice == '1':
            description = input('Enter task description: ').strip()
            try:
                task = add_task(description)
                print(f'Task added with ID {task.id}')
            except ValueError as e:
                print(f'Error: {e}')

        elif choice == '2':
            tasks = list_tasks()
            if not tasks:
                print('No tasks found.')
            else:
                print('\nTasks:')
                for task in tasks:
                    print(f'{task.id}: {task.description} (created at {task.created_at.strftime("%Y-%m-%d %H:%M:%S")})')

        elif choice == '3':
            print('Exiting...')
            break

        else:
            print('Invalid choice, please enter 1, 2, or 3.')


if __name__ == '__main__':
    main()
