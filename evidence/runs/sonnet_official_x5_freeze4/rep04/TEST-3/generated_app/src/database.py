import sqlite3
import datetime
from typing import Optional, List, Tuple

DB_PATH = "notes.db"

def init_database() -> None:
    """Initialize the database and create the notes table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def create_note(title: str, content: str) -> int:
    """Create a new note and return its ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    created_at = datetime.datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO notes (title, content, created_at) VALUES (?, ?, ?)",
        (title, content, created_at)
    )
    note_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return note_id

def get_all_notes() -> List[Tuple[int, str, str, str]]:
    """Retrieve all notes as a list of tuples (id, title, content, created_at)."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, content, created_at FROM notes ORDER BY created_at DESC")
    notes = cursor.fetchall()
    conn.close()
    return notes

def get_note_by_id(note_id: int) -> Optional[Tuple[int, str, str, str]]:
    """Retrieve a single note by ID, or None if not found."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, content, created_at FROM notes WHERE id = ?", (note_id,))
    note = cursor.fetchone()
    conn.close()
    return note
