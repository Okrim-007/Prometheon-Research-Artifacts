import sqlite3
from typing import List, Optional
from src.models import Note

class NoteRepository:
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self._initialize_db()

    def _initialize_db(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def add(self, note: Note) -> Note:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO notes (title, content) VALUES (?, ?)"
                , (note.title, note.content)
            )
            note_id = cursor.lastrowid
            conn.commit()
            return Note(id=note_id, title=note.title, content=note.content)

    def get(self, note_id: int) -> Optional[Note]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, title, content FROM notes WHERE id = ?", (note_id,))
            row = cursor.fetchone()
            if row:
                return Note(id=row[0], title=row[1], content=row[2])
            return None

    def list_all(self) -> List[Note]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, title, content FROM notes ORDER BY id")
            rows = cursor.fetchall()
            return [Note(id=row[0], title=row[1], content=row[2]) for row in rows]

    def update(self, note: Note) -> bool:
        if note.id is None:
            return False
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE notes SET title = ?, content = ? WHERE id = ?",
                (note.title, note.content, note.id),
            )
            conn.commit()
            return cursor.rowcount > 0

    def delete(self, note_id: int) -> bool:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
            conn.commit()
            return cursor.rowcount > 0
