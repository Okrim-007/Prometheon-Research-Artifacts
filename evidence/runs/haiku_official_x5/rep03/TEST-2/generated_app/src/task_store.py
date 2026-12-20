import sqlite3
from datetime import datetime
from typing import NamedTuple, List, Optional

class Task(NamedTuple):
    id: int
    title: str
    description: str
    created_at: str
    completed: bool

class TaskStore:
    def __init__(self, db_path: str = "tasks.db"):
        self.db_path = db_path
        self.conn = None
        self.cursor = None
        self._initialize()
    
    def _initialize(self):
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                created_at TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0
            )
        """)
        self.conn.commit()
    
    def add_task(self, title: str, description: str) -> Task:
        created_at = datetime.now().isoformat()
        self.cursor.execute(
            "INSERT INTO tasks (title, description, created_at, completed) VALUES (?, ?, ?, ?)",
            (title, description, created_at, 0)
        )
        self.conn.commit()
        task_id = self.cursor.lastrowid
        return Task(task_id, title, description, created_at, False)
    
    def list_tasks(self) -> List[Task]:
        self.cursor.execute("SELECT id, title, description, created_at, completed FROM tasks ORDER BY id DESC")
        rows = self.cursor.fetchall()
        return [Task(row[0], row[1], row[2], row[3], bool(row[4])) for row in rows]
    
    def mark_completed(self, task_id: int) -> bool:
        self.cursor.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
        self.conn.commit()
        return self.cursor.rowcount > 0
    
    def delete_task(self, task_id: int) -> bool:
        self.cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self.conn.commit()
        return self.cursor.rowcount > 0
    
    def close(self):
        if self.conn:
            self.conn.close()
