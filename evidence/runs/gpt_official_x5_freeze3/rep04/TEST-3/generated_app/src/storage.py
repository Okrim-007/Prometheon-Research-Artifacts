import sqlite3
from typing import List, Optional
from src.models import Note
from datetime import datetime

class StorageManager:
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self._initialize_db()

    def _initialize_db(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            c = conn.cursor()
            c.execute("""
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)
            conn.commit()

    def add_note(self, note: Note) -> int:
        with sqlite3.connect(self.db_path) as conn:
            c = conn.cursor()
            c.execute(
                "INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)",
                (note.title, note.content, note.created_at.isoformat(), note.updated_at.isoformat())
            )
            conn.commit()
            return c.lastrowid

    def get_note(self, note_id: int) -> Optional[Note]:
        with sqlite3.connect(self.db_path) as conn:
            c = conn.cursor()
            c.execute("SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?", (note_id,))
            row = c.fetchone()
            if row:
                return Note(
                    id=row[0],
                    title=row[1],
                    content=row[2],
                    created_at=datetime.fromisoformat(row[3]),
                    updated_at=datetime.fromisoformat(row[4])
                )
            return None

    def update_note(self, note: Note) -> bool:
        if note.id is None:
            return False
        with sqlite3.connect(self.db_path) as conn:
            c = conn.cursor()
            c.execute(
                """
                UPDATE notes
                SET title = ?, content = ?, updated_at = ?
                WHERE id = ?
                """,
                (note.title, note.content, note.updated_at.isoformat(), note.id)
            )
            conn.commit()
            return c.rowcount > 0

    def delete_note(self, note_id: int) -> bool:
        with sqlite3.connect(self.db_path) as conn:
            c = conn.cursor()
            c.execute("DELETE FROM notes WHERE id = ?", (note_id,))
            conn.commit()
            return c.rowcount > 0

    def list_notes(self) -> List[Note]:
        with sqlite3.connect(self.db_path) as conn:
            c = conn.cursor()
            c.execute("SELECT id, title, content, created_at, updated_at FROM notes ORDER BY created_at DESC")
            rows = c.fetchall()
            notes = []
            for row in rows:
                notes.append(Note(
                    id=row[0],
                    title=row[1],
                    content=row[2],
                    created_at=datetime.fromisoformat(row[3]),
                    updated_at=datetime.fromisoformat(row[4])
                ))
            return notes
