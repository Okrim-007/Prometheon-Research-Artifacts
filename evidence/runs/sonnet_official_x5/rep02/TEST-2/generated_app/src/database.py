import sqlite3
from datetime import datetime
from typing import List, Tuple

DB_PATH = "tasks.db"

def init_database() -> None:
    """Initialize database schema if not exists."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def insert_task(title: str) -> int:
    """Insert a new task and return its id."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    created_at = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO tasks (title, created_at) VALUES (?, ?)",
        (title, created_at)
    )
    task_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return task_id

def get_all_tasks() -> List[Tuple[int, str, str]]:
    """Retrieve all tasks ordered by creation time."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, created_at FROM tasks ORDER BY created_at")
    tasks = cursor.fetchall()
    conn.close()
    return tasks
