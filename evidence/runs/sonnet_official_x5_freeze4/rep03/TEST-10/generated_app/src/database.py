"""Database initialization, schema management, and CRUD operations."""

import sqlite3
import json
from typing import List, Dict, Optional, Any
from pathlib import Path


class Database:
    """Database connection wrapper."""
    
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = None
    
    def __enter__(self):
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            self.conn.close()
    
    def execute(self, query: str, params: tuple = ()) -> sqlite3.Cursor:
        return self.conn.execute(query, params)
    
    def commit(self):
        self.conn.commit()


def init_database(db_path: str) -> None:
    """Initialize database schema.
    
    Args:
        db_path: Path to the SQLite database file
    """
    with Database(db_path) as db:
        # Create documents table
        db.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_path TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                indexed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create chunks table
        db.execute('''
            CREATE TABLE IF NOT EXISTS chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                chunk_index INTEGER NOT NULL,
                content TEXT NOT NULL,
                embedding TEXT NOT NULL,
                FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE
            )
        ''')
        
        # Create index for faster lookups
        db.execute('''
            CREATE INDEX IF NOT EXISTS idx_chunks_document_id 
            ON chunks(document_id)
        ''')
        
        db.commit()


def store_document(db: Database, file_path: str, content: str) -> int:
    """Store a document in the database.
    
    Args:
        db: Database connection
        file_path: Path to the document file
        content: Document content
        
    Returns:
        Document ID
    """
    # Check if document already exists
    cursor = db.execute(
        'SELECT id FROM documents WHERE file_path = ?',
        (file_path,)
    )
    row = cursor.fetchone()
    
    if row:
        # Update existing document
        doc_id = row['id']
        db.execute(
            'UPDATE documents SET content = ?, indexed_at = CURRENT_TIMESTAMP WHERE id = ?',
            (content, doc_id)
        )
        # Delete old chunks
        db.execute('DELETE FROM chunks WHERE document_id = ?', (doc_id,))
    else:
        # Insert new document
        cursor = db.execute(
            'INSERT INTO documents (file_path, content) VALUES (?, ?)',
            (file_path, content)
        )
        doc_id = cursor.lastrowid
    
    return doc_id


def store_chunk(db: Database, document_id: int, chunk_index: int, 
                content: str, embedding: List[float]) -> int:
    """Store a chunk with its embedding.
    
    Args:
        db: Database connection
        document_id: ID of the parent document
        chunk_index: Index of the chunk within the document
        content: Chunk content
        embedding: Embedding vector
        
    Returns:
        Chunk ID
    """
    embedding_json = json.dumps(embedding)
    cursor = db.execute(
        'INSERT INTO chunks (document_id, chunk_index, content, embedding) VALUES (?, ?, ?, ?)',
        (document_id, chunk_index, content, embedding_json)
    )
    return cursor.lastrowid


def get_all_chunks(db: Database) -> List[Dict[str, Any]]:
    """Retrieve all chunks with their embeddings.
    
    Args:
        db: Database connection
        
    Returns:
        List of chunk dictionaries
    """
    cursor = db.execute('''
        SELECT c.id, c.document_id, c.chunk_index, c.content, c.embedding, d.file_path
        FROM chunks c
        JOIN documents d ON c.document_id = d.id
    ''')
    
    chunks = []
    for row in cursor.fetchall():
        chunks.append({
            'id': row['id'],
            'document_id': row['document_id'],
            'chunk_index': row['chunk_index'],
            'content': row['content'],
            'embedding': json.loads(row['embedding']),
            'file_path': row['file_path']
        })
    
    return chunks


def get_document_by_id(db: Database, document_id: int) -> Optional[Dict[str, Any]]:
    """Retrieve a document by ID.
    
    Args:
        db: Database connection
        document_id: Document ID
        
    Returns:
        Document dictionary or None
    """
    cursor = db.execute(
        'SELECT id, file_path, content, indexed_at FROM documents WHERE id = ?',
        (document_id,)
    )
    row = cursor.fetchone()
    
    if row:
        return {
            'id': row['id'],
            'file_path': row['file_path'],
            'content': row['content'],
            'indexed_at': row['indexed_at']
        }
    
    return None
