import sqlite3
import os
from typing import List, Tuple

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tasks.db')

def initialize_database() -> None:
    """Create database and tasks table if they don't exist."""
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

def insert_task(title: str, created_at: str) -> None:
    """Insert a new task into the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO tasks (title, created_at) VALUES (?, ?)', (title, created_at))
    conn.commit()
    conn.close()

def get_all_tasks() -> List[Tuple[int, str, str]]:
    """Retrieve all tasks from the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, created_at FROM tasks ORDER BY created_at DESC')
    tasks = cursor.fetchall()
    conn.close()
    return tasks
