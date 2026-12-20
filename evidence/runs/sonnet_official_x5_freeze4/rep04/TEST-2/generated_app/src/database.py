import sqlite3
import os
from datetime import datetime
from typing import List, Tuple

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tasks.db')

def get_connection() -> sqlite3.Connection:
    """Create and return a database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database() -> None:
    """Initialize the database schema if it doesn't exist."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        conn.commit()
    finally:
        conn.close()

def insert_task(title: str) -> int:
    """Insert a new task and return its ID."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        created_at = datetime.now().isoformat()
        cursor.execute(
            'INSERT INTO tasks (title, created_at) VALUES (?, ?)',
            (title, created_at)
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()

def get_all_tasks() -> List[Tuple[int, str, str]]:
    """Retrieve all tasks as a list of tuples (id, title, created_at)."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, title, created_at FROM tasks ORDER BY created_at DESC')
        rows = cursor.fetchall()
        return [(row['id'], row['title'], row['created_at']) for row in rows]
    finally:
        conn.close()
