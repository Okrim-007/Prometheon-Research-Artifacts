import sqlite3
from sqlite3 import Connection
from datetime import datetime
from src.models import Note

DB_PATH = "notes.db"


def initialize_database() -> None:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


def create_note(note: Note) -> Note:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)"
            , (note.title, note.content, note.created_at.isoformat(), note.updated_at.isoformat())
        )
        note_id = cursor.lastrowid
        conn.commit()
    return Note(id=note_id, title=note.title, content=note.content, created_at=note.created_at, updated_at=note.updated_at)


def get_all_notes() -> list[Note]:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, content, created_at, updated_at FROM notes ORDER BY created_at DESC")
        rows = cursor.fetchall()
    notes = []
    for row in rows:
        note_id, title, content, created_at_str, updated_at_str = row
        created_at = datetime.fromisoformat(created_at_str)
        updated_at = datetime.fromisoformat(updated_at_str)
        notes.append(Note(id=note_id, title=title, content=content, created_at=created_at, updated_at=updated_at))
    return notes


def update_note(note: Note) -> bool:
    if note.id is None:
        return False
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE notes SET title = ?, content = ?, updated_at = ? WHERE id = ?",
            (note.title, note.content, note.updated_at.isoformat(), note.id),
        )
        conn.commit()
        return cursor.rowcount > 0


def delete_note(note_id: int) -> bool:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        conn.commit()
        return cursor.rowcount > 0
