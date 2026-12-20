import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'tasks.db')

def initialize_database():
    """Initialize the database and create tasks table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def insert_task(title, created_at):
    """Insert a new task into the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO tasks (title, created_at) VALUES (?, ?)', (title, created_at))
    conn.commit()
    conn.close()

def get_all_tasks():
    """Retrieve all tasks from the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, created_at FROM tasks ORDER BY id')
    tasks = cursor.fetchall()
    conn.close()
    return tasks
