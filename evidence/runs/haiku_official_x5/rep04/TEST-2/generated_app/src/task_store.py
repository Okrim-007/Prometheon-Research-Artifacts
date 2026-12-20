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
        self.init_db()
    
    def init_db(self):
        self.conn = sqlite3.connect(self.db_path)
        cursor = self.conn.cursor()
        cursor.execute("""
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
        cursor = self.conn.cursor()
        created_at = datetime.now().isoformat()
        cursor.execute(
            "INSERT INTO tasks (title, description, created_at, completed) VALUES (?, ?, ?, ?)",
            (title, description, created_at, 0)
        )
        self.conn.commit()
        task_id = cursor.lastrowid
        return Task(task_id, title, description, created_at, False)
    
    def get_all_tasks(self) -> List[Task]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, title, description, created_at, completed FROM tasks ORDER BY id")
        rows = cursor.fetchall()
        return [Task(row[0], row[1], row[2], row[3], bool(row[4])) for row in rows]
    
    def get_task(self, task_id: int) -> Optional[Task]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, title, description, created_at, completed FROM tasks WHERE id = ?", (task_id,))
        row = cursor.fetchone()
        if row:
            return Task(row[0], row[1], row[2], row[3], bool(row[4]))
        return None
    
    def mark_complete(self, task_id: int) -> bool:
        cursor = self.conn.cursor()
        cursor.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
        self.conn.commit()
        return cursor.rowcount > 0
    
    def delete_task(self, task_id: int) -> bool:
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self.conn.commit()
        return cursor.rowcount > 0
    
    def close(self):
        if self.conn:
            self.conn.close()
