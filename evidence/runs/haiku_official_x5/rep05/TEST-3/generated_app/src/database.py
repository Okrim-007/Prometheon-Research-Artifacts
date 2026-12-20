import sqlite3
import os
from datetime import datetime

def get_db_path():
    app_dir = os.path.expanduser("~/.prometheon_notes")
    os.makedirs(app_dir, exist_ok=True)
    return os.path.join(app_dir, "notes.db")

def init_database():
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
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
    return conn

def close_database(conn):
    if conn:
        conn.close()
