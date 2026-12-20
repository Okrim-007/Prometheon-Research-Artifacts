import sqlite3
from sqlite3 import Connection
from typing import List
from datetime import datetime
from src.models import Note

class NoteStorage:
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self._conn: Connection | None = None
        self._connect()
        self._initialize_schema()

    def _connect(self) -> None:
        self._conn = sqlite3.connect(self.db_path)
        self._conn.row_factory = sqlite3.Row

    def _initialize_schema(self) -> None:
        assert self._conn is not None
        cursor = self._conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def add_note(self, note: Note) -> Note:
        assert self._conn is not None
        cursor = self._conn.cursor()
        cursor.execute(
            "INSERT INTO notes (title, content, created_at) VALUES (?, ?, ?)"
            , (note.title, note.content, note.created_at.isoformat())
        )
        self._conn.commit()
        note_id = cursor.lastrowid
        return Note(id=note_id, title=note.title, content=note.content, created_at=note.created_at)

    def get_all_notes(self) -> List[Note]:
        assert self._conn is not None
        cursor = self._conn.cursor()
        cursor.execute("SELECT id, title, content, created_at FROM notes ORDER BY created_at DESC")
        rows = cursor.fetchall()
        notes = []
        for row in rows:
            notes.append(
                Note(
                    id=row["id"],
                    title=row["title"],
                    content=row["content"],
                    created_at=datetime.fromisoformat(row["created_at"])
                )
            )
        return notes

    def close(self) -> None:
        if self._conn:
            self._conn.close()
            self._conn = None
