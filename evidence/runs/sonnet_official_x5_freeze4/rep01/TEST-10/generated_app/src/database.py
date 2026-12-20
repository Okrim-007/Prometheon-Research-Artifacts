import sqlite3
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional
import numpy as np

from src.config import DB_PATH


class Database:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = None

    def connect(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        return self.conn

    def close(self):
        if self.conn:
            self.conn.close()

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


def init_database(db_path: str = DB_PATH) -> None:
    """Initialize database schema."""
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Documents table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT UNIQUE NOT NULL,
            indexed_at TEXT NOT NULL,
            file_size INTEGER,
            chunk_count INTEGER DEFAULT 0
        )
    """)

    # Chunks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            chunk_index INTEGER NOT NULL,
            content TEXT NOT NULL,
            embedding BLOB NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE
        )
    """)

    # Queries table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query_text TEXT NOT NULL,
            embedding BLOB NOT NULL,
            executed_at TEXT NOT NULL
        )
    """)

    cursor.execute("CREATE INDEX IF NOT EXISTS idx_chunks_document ON chunks(document_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_documents_path ON documents(file_path)")

    conn.commit()
    conn.close()


def store_document(file_path: str, file_size: int, db_path: str = DB_PATH) -> int:
    """Store document metadata and return document ID."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    indexed_at = datetime.utcnow().isoformat()

    cursor.execute("""
        INSERT OR REPLACE INTO documents (file_path, indexed_at, file_size, chunk_count)
        VALUES (?, ?, ?, 0)
    """, (file_path, indexed_at, file_size))

    doc_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return doc_id


def store_chunk(document_id: int, chunk_index: int, content: str, embedding: np.ndarray, db_path: str = DB_PATH) -> int:
    """Store a text chunk with its embedding."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    created_at = datetime.utcnow().isoformat()

    # Serialize embedding as bytes
    embedding_bytes = embedding.astype(np.float32).tobytes()

    cursor.execute("""
        INSERT INTO chunks (document_id, chunk_index, content, embedding, created_at)
        VALUES (?, ?, ?, ?, ?)
    """, (document_id, chunk_index, content, embedding_bytes, created_at))

    chunk_id = cursor.lastrowid

    # Update chunk count
    cursor.execute("""
        UPDATE documents SET chunk_count = chunk_count + 1 WHERE id = ?
    """, (document_id,))

    conn.commit()
    conn.close()
    return chunk_id


def store_query(query_text: str, embedding: np.ndarray, db_path: str = DB_PATH) -> int:
    """Store a query with its embedding."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    executed_at = datetime.utcnow().isoformat()

    embedding_bytes = embedding.astype(np.float32).tobytes()

    cursor.execute("""
        INSERT INTO queries (query_text, embedding, executed_at)
        VALUES (?, ?, ?)
    """, (query_text, embedding_bytes, executed_at))

    query_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return query_id


def get_all_chunks(db_path: str = DB_PATH) -> List[Dict[str, Any]]:
    """Retrieve all chunks with their embeddings."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.id, c.document_id, c.chunk_index, c.content, c.embedding, c.created_at,
               d.file_path
        FROM chunks c
        JOIN documents d ON c.document_id = d.id
        ORDER BY c.document_id, c.chunk_index
    """)

    rows = cursor.fetchall()
    chunks = []
    for row in rows:
        embedding = np.frombuffer(row['embedding'], dtype=np.float32)
        chunks.append({
            'id': row['id'],
            'document_id': row['document_id'],
            'chunk_index': row['chunk_index'],
            'content': row['content'],
            'embedding': embedding,
            'created_at': row['created_at'],
            'file_path': row['file_path']
        })

    conn.close()
    return chunks


def get_document_by_id(document_id: int, db_path: str = DB_PATH) -> Optional[Dict[str, Any]]:
    """Retrieve document metadata by ID."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, file_path, indexed_at, file_size, chunk_count
        FROM documents
        WHERE id = ?
    """, (document_id,))

    row = cursor.fetchone()
    conn.close()

    if row:
        return dict(row)
    return None
