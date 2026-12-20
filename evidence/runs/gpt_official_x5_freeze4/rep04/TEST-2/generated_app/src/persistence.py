import sqlite3

DB_PATH = 'tasks.db'


def initialize_database() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        conn.commit()
    finally:
        conn.close()


def insert_task(description: str, created_at: str) -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO tasks (description, created_at) VALUES (?, ?)', (description, created_at))
        conn.commit()
    finally:
        conn.close()


def fetch_all_tasks() -> list[tuple[int, str, str]]:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, description, created_at FROM tasks ORDER BY id')
        rows = cursor.fetchall()
        return rows
    finally:
        conn.close()
