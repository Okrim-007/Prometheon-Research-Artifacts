import sqlite3
from pathlib import Path
from typing import Optional

_connection: Optional[sqlite3.Connection] = None


def get_connection() -> sqlite3.Connection:
    global _connection
    if _connection is None:
        db_path = Path(__file__).parent.parent / "compliance.db"
        _connection = sqlite3.connect(str(db_path))
        _connection.row_factory = sqlite3.Row
    return _connection


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_entries (
            audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            status TEXT NOT NULL,
            message TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS validation_errors (
            error_id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT NOT NULL,
            field_name TEXT NOT NULL,
            error_message TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    
    conn.commit()


def initialize_database():
    create_tables()
