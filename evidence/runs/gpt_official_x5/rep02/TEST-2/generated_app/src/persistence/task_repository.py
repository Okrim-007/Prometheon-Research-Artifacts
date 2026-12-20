import sqlite3
from typing import List
from src.entities.task import Task

DB_PATH = 'tasks.db'


def initialize_database() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        conn.commit()


def insert_task(task: Task) -> Task:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO tasks (description, created_at) VALUES (?, ?)',
            (task.description, task.created_at.isoformat())
        )
        task_id = cursor.lastrowid
        conn.commit()
    return Task(id=task_id, description=task.description, created_at=task.created_at)


def fetch_all_tasks() -> List[Task]:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT id, description, created_at FROM tasks ORDER BY id')
        rows = cursor.fetchall()
    tasks = []
    for row in rows:
        task_id, description, created_at_str = row
        created_at = datetime.fromisoformat(created_at_str)
        tasks.append(Task(id=task_id, description=description, created_at=created_at))
    return tasks
