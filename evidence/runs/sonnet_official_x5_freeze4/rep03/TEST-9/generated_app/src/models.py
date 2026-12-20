from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime
from src.database import get_connection


@dataclass
class Document:
    """Document model."""
    id: Optional[int]
    path: str
    hash: str
    size: int
    indexed_at: Optional[datetime] = None
    
    @staticmethod
    def create(path, hash_val, size):
        """Create a new document in the database."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO documents (path, hash, size) VALUES (?, ?, ?)",
            (path, hash_val, size)
        )
        conn.commit()
        doc_id = cursor.lastrowid
        conn.close()
        return doc_id
    
    @staticmethod
    def get_by_path(path):
        """Get document by path."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM documents WHERE path = ?", (path,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return Document(
                id=row['id'],
                path=row['path'],
                hash=row['hash'],
                size=row['size'],
                indexed_at=row['indexed_at']
            )
        return None
    
    @staticmethod
    def get_all():
        """Get all documents."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM documents ORDER BY indexed_at DESC")
        rows = cursor.fetchall()
        conn.close()
        return [
            Document(
                id=row['id'],
                path=row['path'],
                hash=row['hash'],
                size=row['size'],
                indexed_at=row['indexed_at']
            )
            for row in rows
        ]
    
    @staticmethod
    def delete(doc_id):
        """Delete document and its chunks."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM documents WHERE id = ?", (doc_id,))
        conn.commit()
        conn.close()
    
    @staticmethod
    def count():
        """Count total documents."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM documents")
        count = cursor.fetchone()['count']
        conn.close()
        return count


@dataclass
class Chunk:
    """Chunk model."""
    id: Optional[int]
    document_id: int
    chunk_index: int
    content: str
    keywords: str
    
    @staticmethod
    def create(document_id, chunk_index, content, keywords):
        """Create a new chunk in the database."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO chunks (document_id, chunk_index, content, keywords) VALUES (?, ?, ?, ?)",
            (document_id, chunk_index, content, keywords)
        )
        conn.commit()
        chunk_id = cursor.lastrowid
        conn.close()
        return chunk_id
    
    @staticmethod
    def get_by_document(document_id):
        """Get all chunks for a document."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM chunks WHERE document_id = ? ORDER BY chunk_index",
            (document_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [
            Chunk(
                id=row['id'],
                document_id=row['document_id'],
                chunk_index=row['chunk_index'],
                content=row['content'],
                keywords=row['keywords']
            )
            for row in rows
        ]
    
    @staticmethod
    def search_by_keywords(keywords):
        """Search chunks by keywords."""
        conn = get_connection()
        cursor = conn.cursor()
        
        # Build query for keyword matching
        conditions = []
        params = []
        for kw in keywords:
            conditions.append("(content LIKE ? OR keywords LIKE ?)")
            params.extend([f"%{kw}%", f"%{kw}%"])
        
        query = f"SELECT * FROM chunks WHERE {' OR '.join(conditions)}"
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        
        return [
            Chunk(
                id=row['id'],
                document_id=row['document_id'],
                chunk_index=row['chunk_index'],
                content=row['content'],
                keywords=row['keywords']
            )
            for row in rows
        ]
    
    @staticmethod
    def count():
        """Count total chunks."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM chunks")
        count = cursor.fetchone()['count']
        conn.close()
        return count


@dataclass
class Query:
    """Query model."""
    id: Optional[int]
    query_text: str
    executed_at: Optional[datetime] = None
    
    @staticmethod
    def create(query_text):
        """Create a new query record."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO queries (query_text) VALUES (?)",
            (query_text,)
        )
        conn.commit()
        query_id = cursor.lastrowid
        conn.close()
        return query_id


@dataclass
class QueryResult:
    """Query result model."""
    id: Optional[int]
    query_id: int
    chunk_id: int
    score: float
    
    @staticmethod
    def create(query_id, chunk_id, score):
        """Create a new query result."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO query_results (query_id, chunk_id, score) VALUES (?, ?, ?)",
            (query_id, chunk_id, score)
        )
        conn.commit()
        conn.close()
