import sqlite3
import uuid
from datetime import datetime
import os

DATABASE = 'app.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_sessions (
            session_id TEXT PRIMARY KEY,
            created_at TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS text_entries (
            id TEXT PRIMARY KEY,
            session_id TEXT NOT NULL,
            text_content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (session_id) REFERENCES user_sessions(session_id)
        )
    ''')
    
    conn.commit()
    conn.close()

def create_session(session_id=None):
    if session_id is None:
        session_id = str(uuid.uuid4())
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            'INSERT INTO user_sessions (session_id, created_at) VALUES (?, ?)',
            (session_id, datetime.utcnow().isoformat())
        )
        conn.commit()
    except sqlite3.IntegrityError:
        pass
    finally:
        conn.close()
    
    return session_id

def create_text_entry(session_id, text_content):
    entry_id = str(uuid.uuid4())
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        'INSERT INTO text_entries (id, session_id, text_content, created_at) VALUES (?, ?, ?, ?)',
        (entry_id, session_id, text_content, datetime.utcnow().isoformat())
    )
    conn.commit()
    conn.close()
    
    return entry_id

def get_entries_by_session(session_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        'SELECT id, session_id, text_content, created_at FROM text_entries WHERE session_id = ? ORDER BY created_at DESC',
        (session_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    
    return [dict(row) for row in rows]
