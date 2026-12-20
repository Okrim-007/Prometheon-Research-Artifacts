"""SQLite database initialization and operations."""
import sqlite3
import pickle
from pathlib import Path
from typing import List, Tuple, Optional
import numpy as np
from src.config import DB_PATH


class Database:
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

    def execute(self, query: str, params: tuple = ()):
        """Execute a query and return cursor."""
        if not self.conn:
            self.connect()
        return self.conn.execute(query, params)

    def commit(self):
        """Commit current transaction."""
        if self.conn:
            self.conn.commit()

    def insert_document(self, file_path: str) -> int:
        """Insert a document and return its ID."""
        cursor = self.execute(
            "INSERT INTO documents (file_path, indexed_at) VALUES (?, datetime('now'))",
            (file_path,)
        )
        self.commit()
        return cursor.lastrowid

    def insert_chunk(self, document_id: int, chunk_text: str, chunk_index: int, embedding: np.ndarray):
        """Insert a text chunk with its embedding."""
        embedding_blob = pickle.dumps(embedding)
        self.execute(
            "INSERT INTO chunks (document_id, chunk_text, chunk_index, embedding) VALUES (?, ?, ?, ?)",
            (document_id, chunk_text, chunk_index, embedding_blob)
        )
        self.commit()

    def get_all_chunks(self) -> List[Tuple[int, str, bytes]]:
        """Retrieve all chunks with their embeddings."""
        cursor = self.execute("SELECT id, chunk_text, embedding FROM chunks")
        return [(row[0], row[1], row[2]) for row in cursor.fetchall()]

    def get_chunk_by_id(self, chunk_id: int) -> Optional[dict]:
        """Retrieve a specific chunk with document info."""
        cursor = self.execute(
            """SELECT c.chunk_text, d.file_path 
               FROM chunks c 
               JOIN documents d ON c.document_id = d.id 
               WHERE c.id = ?""",
            (chunk_id,)
        )
        row = cursor.fetchone()
        if row:
            return {"chunk_text": row[0], "file_path": row[1]}
        return None

    def insert_query(self, question: str, answer: str):
        """Log a query and its answer."""
        self.execute(
            "INSERT INTO query_history (question, answer, queried_at) VALUES (?, ?, datetime('now'))",
            (question, answer)
        )
        self.commit()

    def document_exists(self, file_path: str) -> bool:
        """Check if a document is already indexed."""
        cursor = self.execute("SELECT id FROM documents WHERE file_path = ?", (file_path,))
        return cursor.fetchone() is not None


def init_database(db_path: Path = DB_PATH):
    """Initialize database schema."""
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT UNIQUE NOT NULL,
            indexed_at TIMESTAMP NOT NULL
        )
    """)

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

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS query_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            queried_at TIMESTAMP NOT NULL
        )
    """)

    conn.commit()
    conn.close()
