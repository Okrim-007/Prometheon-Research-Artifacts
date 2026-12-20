import sqlite3
import os
from pathlib import Path


def get_db_path():
    """Get the database file path in the user's local app data directory."""
    app_data = os.getenv('LOCALAPPDATA', os.path.expanduser('~'))
    db_dir = Path(app_data) / 'ExpenseTracker'
    db_dir.mkdir(parents=True, exist_ok=True)
    return db_dir / 'expenses.db'


def get_connection():
    """Create and return a database connection."""
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    """Initialize the database schema if it doesn't exist."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount TEXT NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
