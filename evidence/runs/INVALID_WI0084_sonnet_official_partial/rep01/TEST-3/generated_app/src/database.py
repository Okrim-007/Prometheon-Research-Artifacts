import sqlite3
from datetime import datetime
from typing import List, Optional
from src.models import Note


class DatabaseManager:
    """Manages SQLite database operations for notes."""
    
    def __init__(self, db_path: str = 'notes.db'):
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
    
    def create_tables(self):
        """Create notes table if it doesn't exist."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        ''')
        self.connection.commit()
    
    def create_note(self, note: Note) -> int:
        """Insert a new note and return its ID."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO notes (title, content, created_at, updated_at)
            VALUES (?, ?, ?, ?)
        ''', (note.title, note.content, note.created_at.isoformat(), note.updated_at.isoformat()))
        self.connection.commit()
        return cursor.lastrowid
    
    def get_note(self, note_id: int) -> Optional[Note]:
        """Retrieve a note by ID."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM notes WHERE id = ?', (note_id,))
        row = cursor.fetchone()
        
        if row:
            return Note(
                id=row['id'],
                title=row['title'],
                content=row['content'],
                created_at=datetime.fromisoformat(row['created_at']),
                updated_at=datetime.fromisoformat(row['updated_at'])
            )
        return None
    
    def get_all_notes(self) -> List[Note]:
        """Retrieve all notes ordered by updated_at descending."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM notes ORDER BY updated_at DESC')
        rows = cursor.fetchall()
        
        notes = []
        for row in rows:
            notes.append(Note(
                id=row['id'],
                title=row['title'],
                content=row['content'],
                created_at=datetime.fromisoformat(row['created_at']),
                updated_at=datetime.fromisoformat(row['updated_at'])
            ))
        return notes
    
    def update_note(self, note: Note) -> bool:
        """Update an existing note."""
        if not self.connection:
            self.connect()
        
        note.updated_at = datetime.now()
        cursor = self.connection.cursor()
        cursor.execute('''
            UPDATE notes
            SET title = ?, content = ?, updated_at = ?
            WHERE id = ?
        ''', (note.title, note.content, note.updated_at.isoformat(), note.id))
        self.connection.commit()
        return cursor.rowcount > 0
    
    def delete_note(self, note_id: int) -> bool:
        """Delete a note by ID."""
        if not self.connection:
            self.connect()
        
        cursor = self.connection.cursor()
        cursor.execute('DELETE FROM notes WHERE id = ?', (note_id,))
        self.connection.commit()
        return cursor.rowcount > 0
