from datetime import datetime
from typing import List, Optional
from src.database import get_connection
from src.models import Note


def create_note(title: str, content: str) -> int:
    timestamp = datetime.now().isoformat()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)",
        (title, content, timestamp, timestamp)
    )
    note_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return note_id


def list_notes() -> List[Note]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, content, created_at, updated_at FROM notes ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    return [Note(id=row[0], title=row[1], content=row[2], created_at=row[3], updated_at=row[4]) for row in rows]


def get_note_by_id(note_id: int) -> Optional[Note]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?", (note_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Note(id=row[0], title=row[1], content=row[2], created_at=row[3], updated_at=row[4])
    return None
