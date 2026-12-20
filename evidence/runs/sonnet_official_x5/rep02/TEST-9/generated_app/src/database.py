"""Database connection management and schema initialization."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from src.config import Config


class DatabaseManager:
    """Manages database connections and schema."""
    
    def __init__(self, config: Config):
        self.config = config
        self.config.ensure_app_dir()
        self._initialize_schema()
    
    def _initialize_schema(self):
        """Create database tables if they don't exist."""
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    path TEXT UNIQUE NOT NULL,
                    hash TEXT NOT NULL,
                    indexed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    chunk_count INTEGER DEFAULT 0
                )
            """)
            
            conn.execute("""
                CREATE TABLE IF NOT EXISTS chunks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    document_id INTEGER NOT NULL,
                    content TEXT NOT NULL,
                    chunk_index INTEGER NOT NULL,
                    keywords TEXT NOT NULL,
                    FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE
                )
            """)
            
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_chunks_document_id 
                ON chunks(document_id)
            """)
            
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_chunks_keywords 
                ON chunks(keywords)
            """)
            
            conn.commit()
    
    @contextmanager
    def get_connection(self):
        """Get a database connection context manager."""
        conn = sqlite3.connect(str(self.config.db_path))
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()


def get_connection(config: Config):
    """Get a database connection (convenience function)."""
    db_manager = DatabaseManager(config)
    return db_manager.get_connection()
