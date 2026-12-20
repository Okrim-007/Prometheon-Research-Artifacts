import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List, Optional
from src.models import Note


class DatabaseManager:
    """Manages SQLite database operations for notes application."""

    def __init__(self, db_path: str = "notes.db"):
        """Initialize database manager with specified database file path."""
        self.db_path = db_path
        self.connection: Optional[sqlite3.Connection] = None

    def connect(self) -> None:
        """Establish connection to SQLite database."""
        self.connection = sqlite3.connect(self.db_path)

    def close(self) -> None:
        """Close database connection."""
        if self.connection:
            self.connection.close()
            self.connection = None

    def initialize_schema(self) -> None:
        """Create notes table if it doesn't exist."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        self.connection.commit()

    def create_note(self, title: str, content: str) -> int:
        """Create a new note and return its ID."""
        if not self.connection:
            self.connect()
        
        now = datetime.now().isoformat()
        cursor = self.connection.cursor()
        cursor.execute("""
            INSERT INTO notes (title, content, created_at, updated_at)
            VALUES (?, ?, ?, ?)
        """, (title, content, now, now))
        self.connection.commit()
        return cursor.lastrowid

    def get_all_notes(self) -> List[Note]:
        """Retrieve all notes from database."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT id, title, content, created_at, updated_at
            FROM notes
            ORDER BY updated_at DESC
        """)
        rows = cursor.fetchall()
        return [Note.from_row(row) for row in rows]

    def get_note(self, note_id: int) -> Optional[Note]:
        """Retrieve a specific note by ID."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT id, title, content, created_at, updated_at
            FROM notes
            WHERE id = ?
        """, (note_id,))
        row = cursor.fetchone()
        return Note.from_row(row) if row else None

    def update_note(self, note_id: int, title: str, content: str) -> bool:
        """Update an existing note. Returns True if successful."""
        if not self.connection:
            self.connect()
        
        now = datetime.now().isoformat()
        cursor = self.connection.cursor()
        cursor.execute("""
            UPDATE notes
            SET title = ?, content = ?, updated_at = ?
            WHERE id = ?
        """, (title, content, now, note_id))
        self.connection.commit()
        return cursor.rowcount > 0

    def delete_note(self, note_id: int) -> bool:
        """Delete a note by ID. Returns True if successful."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        self.connection.commit()
        return cursor.rowcount > 0
