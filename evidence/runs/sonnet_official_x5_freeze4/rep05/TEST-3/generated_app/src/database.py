import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List, Optional
from src.models import Note


class Database:
    """Database connection and operations manager."""
    
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self.conn = None
    
    def connect(self):
        """Establish database connection."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
    
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()
    
    def __enter__(self):
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


def init_database(db_path: str = "notes.db") -> None:
    """Initialize database schema if it doesn't exist."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()


def create_note(title: str, content: str, db_path: str = "notes.db") -> int:
    """Create a new note and return its ID."""
    now = datetime.now().isoformat()
    
    with Database(db_path) as db:
        cursor = db.conn.cursor()
        cursor.execute(
            "INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)",
            (title, content, now, now)
        )
        db.conn.commit()
        return cursor.lastrowid


def get_all_notes(db_path: str = "notes.db") -> List[Note]:
    """Retrieve all notes from the database."""
    with Database(db_path) as db:
        cursor = db.conn.cursor()
        cursor.execute(
            "SELECT id, title, content, created_at, updated_at FROM notes ORDER BY updated_at DESC"
        )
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


def get_note_by_id(note_id: int, db_path: str = "notes.db") -> Optional[Note]:
    """Retrieve a specific note by ID."""
    with Database(db_path) as db:
        cursor = db.conn.cursor()
        cursor.execute(
            "SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?",
            (note_id,)
        )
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


def update_note(note_id: int, title: str, content: str, db_path: str = "notes.db") -> bool:
    """Update an existing note. Returns True if successful."""
    now = datetime.now().isoformat()
    
    with Database(db_path) as db:
        cursor = db.conn.cursor()
        cursor.execute(
            "UPDATE notes SET title = ?, content = ?, updated_at = ? WHERE id = ?",
            (title, content, now, note_id)
        )
        db.conn.commit()
        return cursor.rowcount > 0


def delete_note(note_id: int, db_path: str = "notes.db") -> bool:
    """Delete a note by ID. Returns True if successful."""
    with Database(db_path) as db:
        cursor = db.conn.cursor()
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        db.conn.commit()
        return cursor.rowcount > 0
