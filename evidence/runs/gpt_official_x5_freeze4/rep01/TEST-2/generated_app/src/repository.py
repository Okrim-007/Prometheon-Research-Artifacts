import sqlite3
from typing import List
from src.models import Task

class TaskRepository:
    def __init__(self, db_path: str = 'tasks.db'):
        self.db_path = db_path
        self._initialize_db()

    def _initialize_db(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL
                )
            ''')
            conn.commit()

    def add(self, task: Task) -> Task:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO tasks (title, description) VALUES (?, ?)',
                (task.title, task.description)
            )
            task_id = cursor.lastrowid
            conn.commit()
        return Task(id=task_id, title=task.title, description=task.description)

    def list_all(self) -> List[Task]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT id, title, description FROM tasks ORDER BY id')
            rows = cursor.fetchall()
        return [Task(id=row[0], title=row[1], description=row[2]) for row in rows]
