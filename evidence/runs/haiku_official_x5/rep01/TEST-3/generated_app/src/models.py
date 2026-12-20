import sqlite3
from datetime import datetime
from src.database import Database

class Note:
    def __init__(self, id, title, content, created_at, updated_at):
        self.id = id
        self.title = title
        self.content = content
        self.created_at = created_at
        self.updated_at = updated_at

    def __repr__(self):
        return f"Note(id={self.id}, title='{self.title}', created_at='{self.created_at}')"

def create_note(db, title, content):
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO notes (title, content) VALUES (?, ?)',
        (title, content)
    )
    conn.commit()
    return cursor.lastrowid

def get_all_notes(db):
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, content, created_at, updated_at FROM notes ORDER BY updated_at DESC')
    rows = cursor.fetchall()
    return [Note(row[0], row[1], row[2], row[3], row[4]) for row in rows]

def get_note_by_id(db, note_id):
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?', (note_id,))
    row = cursor.fetchone()
    if row:
        return Note(row[0], row[1], row[2], row[3], row[4])
    return None

def update_note(db, note_id, title, content):
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE notes SET title = ?, content = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
        (title, content, note_id)
    )
    conn.commit()
    return cursor.rowcount > 0

def delete_note(db, note_id):
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM notes WHERE id = ?', (note_id,))
    conn.commit()
    return cursor.rowcount > 0
