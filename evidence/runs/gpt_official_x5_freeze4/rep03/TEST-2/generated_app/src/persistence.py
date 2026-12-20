import sqlite3
from typing import List
from src.models import Task

DB_PATH = "tasks.db"


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        conn.commit()


def add_task(task: Task) -> Task:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute(
            "INSERT INTO tasks (description, created_at) VALUES (?, ?)"
            , (task.description, task.created_at.isoformat())
        )
        task_id = c.lastrowid
        conn.commit()
    return Task(id=task_id, description=task.description, created_at=task.created_at)


def list_tasks() -> List[Task]:
    with sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute("SELECT id, description, created_at FROM tasks ORDER BY id")
        rows = c.fetchall()
    tasks = []
    for row in rows:
        id_, description, created_at_str = row
        created_at = Task(id=0, description="", created_at=None).created_at.__class__.fromisoformat(created_at_str)  # datetime.fromisoformat
        created_at = created_at.__class__.fromisoformat(created_at_str)
        tasks.append(Task(id=id_, description=description, created_at=created_at))
    return tasks
