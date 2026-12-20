import sqlite3
from typing import List, Tuple

DB_PATH = 'tasks.db'


def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL
            )
        ''')
        conn.commit()
    finally:
        conn.close()


def insert_task(description: str) -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO tasks (description) VALUES (?)', (description,))
        conn.commit()
    finally:
        conn.close()


def fetch_all_tasks() -> List[Tuple[int, str]]:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, description FROM tasks ORDER BY id')
        rows = cursor.fetchall()
        return rows
    finally:
        conn.close()
