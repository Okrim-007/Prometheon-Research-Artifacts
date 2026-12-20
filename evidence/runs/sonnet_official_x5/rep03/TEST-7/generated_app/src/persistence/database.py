import sqlite3
import os
from pathlib import Path


DB_PATH = Path.home() / ".api_fetcher" / "data.db"


def init_database():
    """Initialize database schema on first run."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS api_configuration (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            api_url TEXT NOT NULL,
            api_key TEXT,
            timeout_seconds INTEGER NOT NULL DEFAULT 30
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fetched_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            url TEXT NOT NULL,
            status_code INTEGER NOT NULL,
            response_body TEXT NOT NULL,
            error_message TEXT
        )
    """)
    
    conn.commit()
    conn.close()


def get_connection():
    """Get a database connection."""
    return sqlite3.connect(DB_PATH)
