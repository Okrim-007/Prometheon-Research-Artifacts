import sqlite3
import sys
from pathlib import Path

def init_db(conn):
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()

def add_task(conn, description):
    cursor = conn.cursor()
    cursor.execute('INSERT INTO tasks (description) VALUES (?)', (description,))
    conn.commit()
    print(f"Task added: {description}")

def list_tasks(conn):
    cursor = conn.cursor()
    cursor.execute('SELECT id, description, created_at FROM tasks ORDER BY id')
    tasks = cursor.fetchall()
    if not tasks:
        print("No tasks found.")
    else:
        print("\nTasks:")
        print("-" * 60)
        for task_id, description, created_at in tasks:
            print(f"{task_id}. {description} (added: {created_at})")
        print("-" * 60)

def main():
    db_path = Path.home() / 'tasks.db'
    conn = sqlite3.connect(db_path)
    init_db(conn)
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python main.py add <task description>")
        print("  python main.py list")
        conn.close()
        return
    
    command = sys.argv[1].lower()
    
    if command == 'add':
        if len(sys.argv) < 3:
            print("Error: Please provide a task description")
        else:
            description = ' '.join(sys.argv[2:])
            add_task(conn, description)
    elif command == 'list':
        list_tasks(conn)
    else:
        print(f"Unknown command: {command}")
        print("Available commands: add, list")
    
    conn.close()

if __name__ == '__main__':
    main()
