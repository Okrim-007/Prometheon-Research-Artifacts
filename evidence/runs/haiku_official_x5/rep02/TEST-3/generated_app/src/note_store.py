from datetime import datetime
from src.database import get_database

def create_note(title, content):
    db = get_database()
    now = datetime.now().isoformat()
    cursor = db.execute(
        "INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)",
        (title, content, now, now)
    )
    db.commit()
    return cursor.lastrowid

def list_notes():
    db = get_database()
    cursor = db.execute(
        "SELECT id, title, created_at, updated_at FROM notes ORDER BY updated_at DESC"
    )
    return cursor.fetchall()

def get_note(note_id):
    db = get_database()
    cursor = db.execute(
        "SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?",
        (note_id,)
    )
    return cursor.fetchone()

def update_note(note_id, title, content):
    db = get_database()
    now = datetime.now().isoformat()
    db.execute(
        "UPDATE notes SET title = ?, content = ?, updated_at = ? WHERE id = ?",
        (title, content, now, note_id)
    )
    db.commit()

def delete_note(note_id):
    db = get_database()
    db.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    db.commit()
