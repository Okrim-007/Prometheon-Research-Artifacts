import sqlite3
from pathlib import Path


def get_db_path():
    """Get the database file path in user home directory."""
    home = Path.home()
    db_dir = home / ".expense_tracker"
    db_dir.mkdir(exist_ok=True)
    return db_dir / "expenses.db"


def get_connection():
    """Get a connection to the expense database."""
    db_path = get_db_path()
    return sqlite3.connect(db_path)


def initialize_database():
    """Initialize the database schema if it doesn't exist."""
    conn = get_connection()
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
