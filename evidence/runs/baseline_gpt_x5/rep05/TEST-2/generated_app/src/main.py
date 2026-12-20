import sqlite3
import sys

DB_PATH = 'tasks.db'

CREATE_TABLE_SQL = '''
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT NOT NULL
);
'''

INSERT_TASK_SQL = 'INSERT INTO tasks (description) VALUES (?)'
SELECT_TASKS_SQL = 'SELECT id, description FROM tasks ORDER BY id'


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(CREATE_TABLE_SQL)
        conn.commit()


def add_task(description: str):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(INSERT_TASK_SQL, (description,))
        conn.commit()


def list_tasks():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(SELECT_TASKS_SQL)
        tasks = cursor.fetchall()
    return tasks


def main():
    if len(sys.argv) < 2:
        print('Usage: python main.py add "task description"')
        print('   or: python main.py list')
        return

    command = sys.argv[1].lower()
    init_db()

    if command == 'add':
        if len(sys.argv) < 3:
            print('Error: Missing task description for add command.')
            return
        description = ' '.join(sys.argv[2:])
        add_task(description)
        print(f'Task added: {description}')
    elif command == 'list':
        tasks = list_tasks()
        if not tasks:
            print('No tasks found.')
        else:
            for tid, desc in tasks:
                print(f'{tid}: {desc}')
    else:
        print(f'Unknown command: {command}')
        print('Usage: python main.py add "task description"')
        print('   or: python main.py list')


if __name__ == '__main__':
    main()
