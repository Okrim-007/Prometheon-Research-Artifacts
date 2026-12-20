import sqlite3
import datetime
from typing import List, Tuple

DB_PATH = "textinput.db"

def init_database() -> None:
    """Initialize the SQLite database and create the text_entries table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS text_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def insert_text_entry(content: str) -> None:
    """Insert a new text entry into the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    created_at = datetime.datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO text_entries (content, created_at) VALUES (?, ?)",
        (content, created_at)
    )
    conn.commit()
    conn.close()

def get_all_text_entries() -> List[Tuple[int, str, str]]:
    """Retrieve all text entries from the database, ordered by creation time descending."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, content, created_at FROM text_entries ORDER BY created_at DESC"
    )
    entries = cursor.fetchall()
    conn.close()
    return entries
