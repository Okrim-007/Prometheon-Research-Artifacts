import sqlite3
import os
from pathlib import Path

DB_PATH = Path.home() / "expense_tracker.db"

def init_database():
    """Initialize the database and create tables if they don't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            description TEXT
        )
    """)
    conn.commit()
    conn.close()

def get_connection():
    """Return a connection to the database."""
    return sqlite3.connect(DB_PATH)
