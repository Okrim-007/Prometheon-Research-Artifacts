import sqlite3
import os
from datetime import datetime
from typing import List, Tuple, Optional

DB_PATH = "tasks.db"

def initialize_database() -> None:
    """Create database and tasks table if they don't exist."""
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
    """Insert a new task and return its ID."""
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
    """Retrieve all tasks ordered by creation date."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, created_at FROM tasks ORDER BY created_at DESC")
    tasks = cursor.fetchall()
    conn.close()
    return tasks