import sqlite3
from typing import List
from src.entities.task import Task
from datetime import datetime

class TaskStorage:
    def __init__(self, db_path: str = 'tasks.db'):
        self.db_path = db_path
        self._conn = sqlite3.connect(self.db_path)
        self._conn.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self):
        with self._conn:
            self._conn.execute(
                '''
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    description TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                '''
            )

    def add_task(self, task: Task) -> Task:
        with self._conn:
            cursor = self._conn.execute(
                'INSERT INTO tasks (description, created_at) VALUES (?, ?)',
                (task.description, task.created_at.isoformat())
            )
            task_id = cursor.lastrowid
        return Task(id=task_id, description=task.description, created_at=task.created_at)

    def list_tasks(self) -> List[Task]:
        cursor = self._conn.execute('SELECT id, description, created_at FROM tasks ORDER BY id')
        rows = cursor.fetchall()
        tasks = []
        for row in rows:
            created_at = datetime.fromisoformat(row['created_at'])
            tasks.append(Task(id=row['id'], description=row['description'], created_at=created_at))
        return tasks

    def close(self):
        self._conn.close()
