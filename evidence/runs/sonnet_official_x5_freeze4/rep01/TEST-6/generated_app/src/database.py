import sqlite3
import os

DB_PATH = "expenses.db"

def init_database():
    """Initialize the database and create tables if they don't exist."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount TEXT NOT NULL,
            description TEXT
        )
    """)
    conn.commit()
    conn.close()

def get_connection():
    """Get a connection to the SQLite database."""
    return sqlite3.connect(DB_PATH)
