import sqlite3
from pathlib import Path
from typing import Optional

def get_db_path() -> Path:
    """Get the database file path in user's local directory."""
    db_dir = Path.home() / '.prometheon_expense'
    db_dir.mkdir(exist_ok=True)
    return db_dir / 'expenses.db'

def get_connection() -> sqlite3.Connection:
    """Get a connection to the SQLite database."""
    db_path = get_db_path()
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    return conn

def create_tables(conn: sqlite3.Connection) -> None:
    """Create database schema if it doesn't exist."""
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            description TEXT,
            created_at TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL,
            amount TEXT NOT NULL,
            description TEXT,
            date TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (category_id) REFERENCES categories(id)
        )
    ''')
    
    conn.commit()

def init_database() -> sqlite3.Connection:
    """Initialize database and return connection."""
    conn = get_connection()
    create_tables(conn)
    return conn
