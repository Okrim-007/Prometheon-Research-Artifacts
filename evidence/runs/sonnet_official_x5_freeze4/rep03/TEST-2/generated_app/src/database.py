import sqlite3
import os
from typing import List, Tuple

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'tasks.db')

def initialize_database() -> None:
    """Create the database and tasks table if they don't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def insert_task(description: str) -> int:
    """Insert a new task and return its ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO tasks (description) VALUES (?)', (description,))
    task_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return task_id

def get_all_tasks() -> List[Tuple[int, str, str]]:
    """Retrieve all tasks as a list of (id, description, created_at) tuples."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, description, created_at FROM tasks ORDER BY id')
    tasks = cursor.fetchall()
    conn.close()
    return tasks
