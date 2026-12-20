import sqlite3
from pathlib import Path
from typing import Optional
from src.config import Config


_connection: Optional[sqlite3.Connection] = None


def init_database(config: Config):
    """Initialize the database schema."""
    config.ensure_app_dir()
    conn = sqlite3.connect(config.get_db_path())
    cursor = conn.cursor()
    
    # Create documents table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT UNIQUE NOT NULL,
            content_hash TEXT NOT NULL,
            indexed_at TIMESTAMP NOT NULL,
            file_size INTEGER NOT NULL
        )
    """)
    
    # Create chunks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            chunk_index INTEGER NOT NULL,
            content TEXT NOT NULL,
            keywords TEXT NOT NULL,
            FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE
        )
    """)
    
    # Create indexes
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_chunks_document_id 
        ON chunks(document_id)
    """)
    
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_chunks_keywords 
        ON chunks(keywords)
    """)
    
    conn.commit()
    conn.close()


def get_connection(config: Config) -> sqlite3.Connection:
    """Get or create a database connection."""
    global _connection
    if _connection is None:
        _connection = sqlite3.connect(config.get_db_path())
        _connection.row_factory = sqlite3.Row
    return _connection


class Database:
    """Database access wrapper."""
    
    def __init__(self, config: Config):
        self.config = config
        self.conn = get_connection(config)
        
    def close(self):
        """Close the database connection."""
        global _connection
        if _connection:
            _connection.close()
            _connection = None
