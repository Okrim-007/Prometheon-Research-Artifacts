import sqlite3
from sqlite3 import Connection
from typing import Optional, List
from src.models.note import Note
from datetime import datetime

class Database:
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self.conn: Optional[Connection] = None

    def connect(self) -> None:
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self) -> None:
        assert self.conn is not None
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def add_note(self, note: Note) -> int:
        assert self.conn is not None
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)",
            (note.title, note.content, note.created_at.isoformat(), note.updated_at.isoformat())
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_note(self, note_id: int) -> Optional[Note]:
        assert self.conn is not None
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM notes WHERE id = ?", (note_id,))
        row = cursor.fetchone()
        if row is None:
            return None
        return Note(
            id=row["id"],
            title=row["title"],
            content=row["content"],
            created_at=datetime.fromisoformat(row["created_at"]),
            updated_at=datetime.fromisoformat(row["updated_at"])
        )

    def update_note(self, note: Note) -> bool:
        assert self.conn is not None
        if note.id is None:
            return False
        cursor = self.conn.cursor()
        cursor.execute(
            """
            UPDATE notes
            SET title = ?, content = ?, updated_at = ?
            WHERE id = ?
            """,
            (note.title, note.content, note.updated_at.isoformat(), note.id)
        )
        self.conn.commit()
        return cursor.rowcount > 0

    def delete_note(self, note_id: int) -> bool:
        assert self.conn is not None
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        self.conn.commit()
        return cursor.rowcount > 0

    def list_notes(self) -> List[Note]:
        assert self.conn is not None
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM notes ORDER BY updated_at DESC")
        rows = cursor.fetchall()
        notes = []
        for row in rows:
            notes.append(Note(
                id=row["id"],
                title=row["title"],
                content=row["content"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"])
            ))
        return notes

    def close(self) -> None:
        if self.conn:
            self.conn.close()
            self.conn = None
