import sqlite3
from pathlib import Path
from typing import Optional

_connection: Optional[sqlite3.Connection] = None

def get_connection(db_path: Path) -> sqlite3.Connection:
    global _connection
    if _connection is None:
        _connection = sqlite3.connect(str(db_path))
        _connection.row_factory = sqlite3.Row
    return _connection

def init_database(db_path: Path) -> None:
    conn = get_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Document (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT UNIQUE NOT NULL,
            file_hash TEXT NOT NULL,
            indexed_at TEXT NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS DocumentChunk (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            chunk_index INTEGER NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT NOT NULL,
            FOREIGN KEY (document_id) REFERENCES Document(id) ON DELETE CASCADE
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Query (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query_text TEXT NOT NULL,
            executed_at TEXT NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS QueryResult (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query_id INTEGER NOT NULL,
            chunk_id INTEGER NOT NULL,
            similarity_score REAL NOT NULL,
            FOREIGN KEY (query_id) REFERENCES Query(id) ON DELETE CASCADE,
            FOREIGN KEY (chunk_id) REFERENCES DocumentChunk(id) ON DELETE CASCADE
        )
    """)
    
    conn.commit()

def close_connection() -> None:
    global _connection
    if _connection is not None:
        _connection.close()
        _connection = None
