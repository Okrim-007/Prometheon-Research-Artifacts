import sqlite3
from datetime import datetime
from typing import List, Optional
from pathlib import Path


class DatabaseManager:
    """Manages SQLite database operations for notes."""
    
    def __init__(self, db_path: str = "notes.db"):
        self.db_path = db_path
        self.connection: Optional[sqlite3.Connection] = None
    
    def connect(self) -> None:
        """Establish database connection."""
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
    
    def close(self) -> None:
        """Close database connection."""
        if self.connection:
            self.connection.close()
            self.connection = None
    
    def create_tables(self) -> None:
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
    
    def get_note(self, note_id: int) -> Optional[tuple]:
        """Retrieve a note by ID."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT id, title, content, created_at, updated_at
            FROM notes
            WHERE id = ?
        """, (note_id,))
        row = cursor.fetchone()
        return tuple(row) if row else None
    
    def get_all_notes(self) -> List[tuple]:
        """Retrieve all notes ordered by updated_at descending."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT id, title, content, created_at, updated_at
            FROM notes
            ORDER BY updated_at DESC
        """)
        return [tuple(row) for row in cursor.fetchall()]
    
    def update_note(self, note_id: int, title: str, content: str) -> bool:
        """Update an existing note."""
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
        """Delete a note by ID."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        self.connection.commit()
        return cursor.rowcount > 0
    
    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
