import sqlite3
from typing import List
from src.models import Task
from datetime import datetime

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


def add_task(description: str, created_at: datetime) -> Task:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute(
            'INSERT INTO tasks (description, created_at) VALUES (?, ?)',
            (description, created_at.isoformat())
        )
        task_id = c.lastrowid
        conn.commit()
        return Task(id=task_id, description=description, created_at=created_at)


def get_all_tasks() -> List[Task]:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT id, description, created_at FROM tasks ORDER BY id')
        rows = c.fetchall()
        tasks = []
        for row in rows:
            task_id, description, created_at_str = row
            created_at = datetime.fromisoformat(created_at_str)
            tasks.append(Task(id=task_id, description=description, created_at=created_at))
        return tasks
