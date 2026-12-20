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
    
    def connect(self) -> None:
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
    
    def close(self) -> None:
        if self.conn:
            self.conn.close()
    
    def initialize(self) -> None:
        if not self.conn:
            self.connect()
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
    
    def insert_task(self, title: str, description: str) -> Task:
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        created_at = datetime.utcnow().isoformat()
        cursor.execute(
            "INSERT INTO tasks (title, description, created_at, completed) VALUES (?, ?, ?, ?)",
            (title, description, created_at, 0)
        )
        self.conn.commit()
        task_id = cursor.lastrowid
        return Task(id=task_id, title=title, description=description, created_at=created_at, completed=False)
    
    def get_all_tasks(self) -> List[Task]:
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, title, description, created_at, completed FROM tasks ORDER BY created_at DESC")
        rows = cursor.fetchall()
        return [Task(id=row[0], title=row[1], description=row[2], created_at=row[3], completed=bool(row[4])) for row in rows]
    
    def mark_completed(self, task_id: int) -> None:
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        cursor.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
        self.conn.commit()
