"""SQLite database management for RAG system."""
import sqlite3
import pickle
from pathlib import Path
from typing import List, Tuple, Optional
from src.config import DB_PATH


class Database:
    """Database interface for RAG operations."""
    
    def __init__(self, db_path: Path = DB_PATH):
        self.db_path = db_path
        self.conn = None
    
    def connect(self):
        """Establish database connection."""
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row
        return self.conn
    
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()
            self.conn = None
    
    def __enter__(self):
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
    
    def insert_document(self, file_path: str, content: str) -> int:
        """Insert a document and return its ID."""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO documents (file_path, content) VALUES (?, ?)",
            (file_path, content)
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def insert_chunk(self, document_id: int, chunk_text: str, chunk_index: int, embedding: list) -> int:
        """Insert a text chunk with its embedding."""
        cursor = self.conn.cursor()
        embedding_blob = pickle.dumps(embedding)
        cursor.execute(
            "INSERT INTO chunks (document_id, chunk_text, chunk_index, embedding) VALUES (?, ?, ?, ?)",
            (document_id, chunk_text, chunk_index, embedding_blob)
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_all_chunks(self) -> List[Tuple[int, str, bytes]]:
        """Retrieve all chunks with their embeddings."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, chunk_text, embedding FROM chunks")
        return cursor.fetchall()
    
    def get_chunk_by_id(self, chunk_id: int) -> Optional[dict]:
        """Retrieve a specific chunk by ID."""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT c.id, c.chunk_text, c.chunk_index, d.file_path FROM chunks c JOIN documents d ON c.document_id = d.id WHERE c.id = ?",
            (chunk_id,)
        )
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    
    def insert_query(self, query_text: str, results: str) -> int:
        """Log a query and its results."""
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO query_history (query_text, results) VALUES (?, ?)",
            (query_text, results)
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def document_exists(self, file_path: str) -> bool:
        """Check if a document is already indexed."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT id FROM documents WHERE file_path = ?", (file_path,))
        return cursor.fetchone() is not None


def init_database(db_path: Path = DB_PATH):
    """Initialize the database schema."""
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    
    # Create documents table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT UNIQUE NOT NULL,
            content TEXT NOT NULL,
            indexed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create chunks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            chunk_text TEXT NOT NULL,
            chunk_index INTEGER NOT NULL,
            embedding BLOB NOT NULL,
            FOREIGN KEY (document_id) REFERENCES documents(id)
        )
    """)
    
    # Create query history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS query_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query_text TEXT NOT NULL,
            results TEXT,
            queried_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()
    print(f"Database initialized at {db_path}")
