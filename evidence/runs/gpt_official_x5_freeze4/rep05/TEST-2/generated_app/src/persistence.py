import sqlite3
from typing import List
from src.models import Task

DB_PATH = 'tasks.db'


def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        conn.commit()
    finally:
        conn.close()


def add_task(description: str, created_at: str) -> int:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO tasks (description, created_at) VALUES (?, ?)', (description, created_at))
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def list_tasks() -> List[Task]:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, description, created_at FROM tasks ORDER BY id')
        rows = cursor.fetchall()
        tasks = []
        for row in rows:
            task_id, description, created_at_str = row
            tasks.append(Task(id=task_id, description=description, created_at=datetime.fromisoformat(created_at_str)))
        return tasks
    finally:
        conn.close()
