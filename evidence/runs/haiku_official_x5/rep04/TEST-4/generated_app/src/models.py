import sqlite3
from datetime import datetime
from uuid import uuid4
from src.database import get_db_connection, close_db_connection

class UserSession:
    def __init__(self, session_id, created_at=None):
        self.session_id = session_id
        self.created_at = created_at or datetime.utcnow().isoformat()
    
    def save(self):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT OR IGNORE INTO user_sessions (session_id, created_at) VALUES (?, ?)',
            (self.session_id, self.created_at)
        )
        conn.commit()
        close_db_connection(conn)

class TextEntry:
    def __init__(self, text_content, session_id, entry_id=None, created_at=None):
        self.id = entry_id or str(uuid4())
        self.session_id = session_id
        self.text_content = text_content
        self.created_at = created_at or datetime.utcnow().isoformat()
    
    def to_dict(self):
        return {
            'id': self.id,
            'text_content': self.text_content,
            'created_at': self.created_at
        }

def create_session(session_id):
    session = UserSession(session_id)
    session.save()
    return session

def save_text_entry(text_content, session_id):
    entry = TextEntry(text_content, session_id)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO text_entries (id, session_id, text_content, created_at) VALUES (?, ?, ?, ?)',
        (entry.id, entry.session_id, entry.text_content, entry.created_at)
    )
    conn.commit()
    close_db_connection(conn)
    return entry

def get_entries_by_session(session_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'SELECT id, text_content, created_at FROM text_entries WHERE session_id = ? ORDER BY created_at DESC',
        (session_id,)
    )
    rows = cursor.fetchall()
    close_db_connection(conn)
    
    entries = []
    for row in rows:
        entry = TextEntry(row['text_content'], session_id, row['id'], row['created_at'])
        entries.append(entry)
    return entries
