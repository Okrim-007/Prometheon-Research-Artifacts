import sqlite3
from typing import List, Optional
from src.models.note import Note

class Database:
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self) -> None:
        with self.conn:
            self.conn.execute(
                """
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL
                )
                """
            )

    def add_note(self, note: Note) -> int:
        with self.conn:
            cursor = self.conn.execute(
                "INSERT INTO notes (title, content) VALUES (?, ?)"
                , (note.title, note.content)
            )
            return cursor.lastrowid

    def get_note(self, note_id: int) -> Optional[Note]:
        cursor = self.conn.execute(
            "SELECT id, title, content FROM notes WHERE id = ?", (note_id,)
        )
        row = cursor.fetchone()
        if row:
            return Note(id=row["id"], title=row["title"], content=row["content"])
        return None

    def get_all_notes(self) -> List[Note]:
        cursor = self.conn.execute(
            "SELECT id, title, content FROM notes ORDER BY id"
        )
        rows = cursor.fetchall()
        return [Note(id=row["id"], title=row["title"], content=row["content"]) for row in rows]

    def update_note(self, note: Note) -> bool:
        if note.id is None:
            return False
        with self.conn:
            cursor = self.conn.execute(
                "UPDATE notes SET title = ?, content = ? WHERE id = ?",
                (note.title, note.content, note.id)
            )
            return cursor.rowcount > 0

    def delete_note(self, note_id: int) -> bool:
        with self.conn:
            cursor = self.conn.execute(
                "DELETE FROM notes WHERE id = ?", (note_id,)
            )
            return cursor.rowcount > 0

    def close(self) -> None:
        self.conn.close()
