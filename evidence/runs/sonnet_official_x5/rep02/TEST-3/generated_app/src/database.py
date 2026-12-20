import sqlite3
from datetime import datetime
from typing import List, Optional, Tuple

DB_PATH = "notes.db"

def get_connection() -> sqlite3.Connection:
    """Get database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database() -> None:
    """Initialize database schema."""
    conn = get_connection()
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

def create_note(title: str, content: str) -> int:
    """Create a new note and return its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)",
        (title, content, now, now)
    )
    note_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return note_id

def get_all_notes() -> List[Tuple[int, str, str, str, str]]:
    """Get all notes as list of tuples (id, title, content, created_at, updated_at)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, content, created_at, updated_at FROM notes ORDER BY updated_at DESC")
    notes = cursor.fetchall()
    conn.close()
    return [(row[0], row[1], row[2], row[3], row[4]) for row in notes]

def get_note_by_id(note_id: int) -> Optional[Tuple[int, str, str, str, str]]:
    """Get a single note by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?", (note_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return (row[0], row[1], row[2], row[3], row[4])
    return None

def update_note(note_id: int, title: str, content: str) -> bool:
    """Update an existing note. Returns True if successful."""
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().isoformat()
    cursor.execute(
        "UPDATE notes SET title = ?, content = ?, updated_at = ? WHERE id = ?",
        (title, content, now, note_id)
    )
    success = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return success

def delete_note(note_id: int) -> bool:
    """Delete a note by ID. Returns True if successful."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    success = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return success
