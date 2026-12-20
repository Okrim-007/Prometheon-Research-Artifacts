import sqlite3
from sqlite3 import Connection
from typing import List
from datetime import datetime
from src.models import Note

DB_PATH = 'notes.db'


def get_connection() -> Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        ''')
        conn.commit()


def create_note(title: str, content: str) -> Note:
    now = datetime.utcnow().isoformat()
    with get_connection() as conn:
        cursor = conn.execute(
            'INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)',
            (title, content, now, now)
        )
        note_id = cursor.lastrowid
        conn.commit()
    return Note(id=note_id, title=title, content=content, created_at=datetime.fromisoformat(now), updated_at=datetime.fromisoformat(now))


def get_all_notes() -> List[Note]:
    with get_connection() as conn:
        cursor = conn.execute('SELECT id, title, content, created_at, updated_at FROM notes ORDER BY created_at DESC')
        rows = cursor.fetchall()
    return [Note.from_row(row) for row in rows]


def update_note(note_id: int, title: str, content: str) -> bool:
    now = datetime.utcnow().isoformat()
    with get_connection() as conn:
        cursor = conn.execute(
            'UPDATE notes SET title = ?, content = ?, updated_at = ? WHERE id = ?',
            (title, content, now, note_id)
        )
        conn.commit()
        return cursor.rowcount > 0


def delete_note(note_id: int) -> bool:
    with get_connection() as conn:
        cursor = conn.execute('DELETE FROM notes WHERE id = ?', (note_id,))
        conn.commit()
        return cursor.rowcount > 0
