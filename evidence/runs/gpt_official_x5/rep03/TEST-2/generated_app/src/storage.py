import sqlite3
from datetime import datetime
from typing import List
from src.models import Task

DB_PATH = 'tasks.db'


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        conn.commit()


def add_task(description: str) -> Task:
    created_at = datetime.utcnow().isoformat()
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('INSERT INTO tasks (description, created_at) VALUES (?, ?)', (description, created_at))
        task_id = c.lastrowid
        conn.commit()
    return Task(id=task_id, description=description, created_at=datetime.fromisoformat(created_at))


def list_tasks() -> List[Task]:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT id, description, created_at FROM tasks ORDER BY id')
        rows = c.fetchall()
    tasks = [Task(id=row[0], description=row[1], created_at=datetime.fromisoformat(row[2])) for row in rows]
    return tasks
