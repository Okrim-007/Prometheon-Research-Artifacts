import sys
import src.business_logic as bl


def main() -> None:
    bl.persistence.init_db()
    print('Simple Task Manager')
    print('Commands: add <task>, list, exit')

    while True:
        try:
            command = input('> ').strip()
        except EOFError:
            print()
            break

        if not command:
            continue

        if command == 'exit':
            break

        if command == 'list':
            tasks = bl.list_tasks()
            if not tasks:
                print('No tasks found.')
            else:
                for tid, desc in tasks:
                    print(f'{tid}: {desc}')
            continue

        if command.startswith('add '):
            task_desc = command[4:].strip()
            try:
                bl.add_task(task_desc)
                print('Task added.')
            except ValueError as e:
                print(f'Error: {e}')
            continue

        print('Unknown command. Use add <task>, list, or exit.')


if __name__ == '__main__':
    main()
