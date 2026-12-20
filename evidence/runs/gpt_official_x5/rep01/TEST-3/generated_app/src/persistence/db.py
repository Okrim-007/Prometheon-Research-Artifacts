import sqlite3
from sqlite3 import Connection
from typing import List, Optional
from datetime import datetime
from src.models.note import Note

class Database:
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self.conn: Optional[Connection] = None
        self._connect()
        self._create_table()

    def _connect(self) -> None:
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

    def _create_table(self) -> None:
        sql = """
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
        self.conn.execute(sql)
        self.conn.commit()

    def add_note(self, note: Note) -> int:
        sql = "INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)"
        cur = self.conn.execute(sql, (note.title, note.content, note.created_at.isoformat(), note.updated_at.isoformat()))
        self.conn.commit()
        return cur.lastrowid

    def get_note(self, note_id: int) -> Optional[Note]:
        sql = "SELECT * FROM notes WHERE id = ?"
        cur = self.conn.execute(sql, (note_id,))
        row = cur.fetchone()
        if row:
            return Note(
                id=row["id"],
                title=row["title"],
                content=row["content"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"])
            )
        return None

    def update_note(self, note: Note) -> bool:
        if note.id is None:
            return False
        sql = """
        UPDATE notes
        SET title = ?, content = ?, updated_at = ?
        WHERE id = ?
        """
        cur = self.conn.execute(sql, (note.title, note.content, note.updated_at.isoformat(), note.id))
        self.conn.commit()
        return cur.rowcount > 0

    def delete_note(self, note_id: int) -> bool:
        sql = "DELETE FROM notes WHERE id = ?"
        cur = self.conn.execute(sql, (note_id,))
        self.conn.commit()
        return cur.rowcount > 0

    def list_notes(self) -> List[Note]:
        sql = "SELECT * FROM notes ORDER BY created_at DESC"
        cur = self.conn.execute(sql)
        rows = cur.fetchall()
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
