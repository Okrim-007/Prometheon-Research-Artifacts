import sqlite3
from datetime import datetime
from typing import List, Optional, NamedTuple

class Task(NamedTuple):
    id: int
    title: str
    description: str
    created_at: str
    completed: bool

class TaskStore:
    def __init__(self, db_path: str = "tasks.db"):
        self.db_path = db_path
        self.connection: Optional[sqlite3.Connection] = None
        self._initialize_connection()
        self._initialize_schema()
    
    def _initialize_connection(self) -> None:
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
    
    def _initialize_schema(self) -> None:
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                created_at TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0
            )
        """)
        self.connection.commit()
    
    def add_task(self, title: str, description: str) -> Task:
        cursor = self.connection.cursor()
        created_at = datetime.now().isoformat()
        cursor.execute(
            "INSERT INTO tasks (title, description, created_at, completed) VALUES (?, ?, ?, ?)",
            (title, description, created_at, 0)
        )
        self.connection.commit()
        task_id = cursor.lastrowid
        return Task(id=task_id, title=title, description=description, created_at=created_at, completed=False)
    
    def list_tasks(self) -> List[Task]:
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, title, description, created_at, completed FROM tasks ORDER BY created_at DESC")
        rows = cursor.fetchall()
        return [Task(id=row[0], title=row[1], description=row[2], created_at=row[3], completed=bool(row[4])) for row in rows]
    
    def get_task(self, task_id: int) -> Optional[Task]:
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, title, description, created_at, completed FROM tasks WHERE id = ?", (task_id,))
        row = cursor.fetchone()
        if row:
            return Task(id=row[0], title=row[1], description=row[2], created_at=row[3], completed=bool(row[4]))
        return None
    
    def mark_completed(self, task_id: int) -> bool:
        cursor = self.connection.cursor()
        cursor.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
        self.connection.commit()
        return cursor.rowcount > 0
    
    def delete_task(self, task_id: int) -> bool:
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self.connection.commit()
        return cursor.rowcount > 0
    
    def close(self) -> None:
        if self.connection:
            self.connection.close()
