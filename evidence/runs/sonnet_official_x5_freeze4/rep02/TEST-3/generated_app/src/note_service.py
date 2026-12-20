import sqlite3
from typing import List, Optional, Dict, Any
from src.database import get_connection

def create_note(title: str, content: str) -> int:
    """Create a new note and return its ID."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO notes (title, content) VALUES (?, ?)',
            (title, content)
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()

def save_note(note_id: int, title: str, content: str) -> bool:
    """Update an existing note."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE notes SET title = ?, content = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
            (title, content, note_id)
        )
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()

def get_all_notes() -> List[Dict[str, Any]]:
    """Retrieve all notes from the database."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, title, content, created_at, updated_at FROM notes ORDER BY updated_at DESC')
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()

def get_note_by_id(note_id: int) -> Optional[Dict[str, Any]]:
    """Retrieve a specific note by ID."""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?', (note_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()

def list_notes() -> List[Dict[str, Any]]:
    """List all notes (alias for get_all_notes)."""
    return get_all_notes()

def view_note(note_id: int) -> Optional[Dict[str, Any]]:
    """View a specific note (alias for get_note_by_id)."""
    return get_note_by_id(note_id)
