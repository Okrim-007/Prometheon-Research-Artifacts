import sqlite3
from typing import List
from src.entities import Task

DB_PATH = 'tasks.db'


def initialize_database() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL
            )
        ''')
        conn.commit()


def insert_task(task: Task) -> Task:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO tasks (description) VALUES (?)', (task.description,))
        conn.commit()
        task_id = cursor.lastrowid
        return Task(id=task_id, description=task.description)


def fetch_all_tasks() -> List[Task]:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT id, description FROM tasks ORDER BY id')
        rows = cursor.fetchall()
        return [Task(id=row[0], description=row[1]) for row in rows]
