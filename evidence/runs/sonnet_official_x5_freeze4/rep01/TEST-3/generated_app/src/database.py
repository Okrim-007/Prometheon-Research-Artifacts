import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List, Optional
from src.models import Note


class DatabaseManager:
    """Manages SQLite database connection and operations."""

    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self.connection: Optional[sqlite3.Connection] = None

    def connect(self):
        """Establish database connection."""
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row

    def close(self):
        """Close database connection."""
        if self.connection:
            self.connection.close()
            self.connection = None

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


def init_database(db_path: str = "notes.db"):
    """Initialize the database schema."""
    with DatabaseManager(db_path) as db:
        cursor = db.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP NOT NULL,
                updated_at TIMESTAMP NOT NULL
            )
        """)
        db.connection.commit()


def create_note(title: str, content: str, db_path: str = "notes.db") -> int:
    """Create a new note and return its ID."""
    now = datetime.now()
    with DatabaseManager(db_path) as db:
        cursor = db.connection.cursor()
        cursor.execute("""
            INSERT INTO notes (title, content, created_at, updated_at)
            VALUES (?, ?, ?, ?)
        """, (title, content, now, now))
        db.connection.commit()
        return cursor.lastrowid


def get_all_notes(db_path: str = "notes.db") -> List[Note]:
    """Retrieve all notes from the database."""
    with DatabaseManager(db_path) as db:
        cursor = db.connection.cursor()
        cursor.execute("""
            SELECT id, title, content, created_at, updated_at
            FROM notes
            ORDER BY updated_at DESC
        """)
        rows = cursor.fetchall()
        return [
            Note(
                id=row["id"],
                title=row["title"],
                content=row["content"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"])
            )
            for row in rows
        ]


def get_note_by_id(note_id: int, db_path: str = "notes.db") -> Optional[Note]:
    """Retrieve a specific note by ID."""
    with DatabaseManager(db_path) as db:
        cursor = db.connection.cursor()
        cursor.execute("""
            SELECT id, title, content, created_at, updated_at
            FROM notes
            WHERE id = ?
        """, (note_id,))
        row = cursor.fetchone()
        if row:
            return Note(
                id=row["id"],
                title=row["title"],
                content=row["content"],
                created_at=datetime.fromisoformat(row["created_at"]),
                updated_at=datetime.fromisoformat(row["updated_at"])
            )
        return None


def update_note(note_id: int, title: str, content: str, db_path: str = "notes.db"):
    """Update an existing note."""
    now = datetime.now()
    with DatabaseManager(db_path) as db:
        cursor = db.connection.cursor()
        cursor.execute("""
            UPDATE notes
            SET title = ?, content = ?, updated_at = ?
            WHERE id = ?
        """, (title, content, now, note_id))
        db.connection.commit()


def delete_note(note_id: int, db_path: str = "notes.db"):
    """Delete a note by ID."""
    with DatabaseManager(db_path) as db:
        cursor = db.connection.cursor()
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        db.connection.commit()
