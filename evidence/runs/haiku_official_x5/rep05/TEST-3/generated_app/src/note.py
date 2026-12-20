from datetime import datetime
from src.database import get_db_path
import sqlite3

class Note:
    def __init__(self, id, title, content, created_at, updated_at):
        self.id = id
        self.title = title
        self.content = content
        self.created_at = created_at
        self.updated_at = updated_at
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

def create_note(conn, title, content):
    cursor = conn.cursor()
    now = datetime.utcnow().isoformat()
    
    cursor.execute("""
        INSERT INTO notes (title, content, created_at, updated_at)
        VALUES (?, ?, ?, ?)
    """, (title, content, now, now))
    
    conn.commit()
    note_id = cursor.lastrowid
    
    return {
        'id': note_id,
        'title': title,
        'content': content,
        'created_at': now,
        'updated_at': now
    }

def list_notes(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, content, created_at, updated_at FROM notes ORDER BY updated_at DESC")
    rows = cursor.fetchall()
    
    notes = []
    for row in rows:
        notes.append({
            'id': row[0],
            'title': row[1],
            'content': row[2],
            'created_at': row[3],
            'updated_at': row[4]
        })
    
    return notes

def get_note(conn, note_id):
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?", (note_id,))
    row = cursor.fetchone()
    
    if row:
        return {
            'id': row[0],
            'title': row[1],
            'content': row[2],
            'created_at': row[3],
            'updated_at': row[4]
        }
    return None

def update_note(conn, note_id, title, content):
    cursor = conn.cursor()
    now = datetime.utcnow().isoformat()
    
    cursor.execute("""
        UPDATE notes
        SET title = ?, content = ?, updated_at = ?
        WHERE id = ?
    """, (title, content, now, note_id))
    
    conn.commit()

def delete_note(conn, note_id):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
