import sqlite3
from datetime import datetime
from typing import List, Optional, Tuple
from src.db import get_connection

class DocumentModel:
    @staticmethod
    def create(file_path: str, file_hash: str, file_size: int) -> int:
        """Create a new document record."""
        conn = get_connection()
        cursor = conn.cursor()
        indexed_at = datetime.now().isoformat()
        cursor.execute(
            "INSERT INTO documents (file_path, file_hash, file_size, indexed_at) VALUES (?, ?, ?, ?)",
            (file_path, file_hash, file_size, indexed_at)
        )
        doc_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return doc_id
    
    @staticmethod
    def get_by_path(file_path: str) -> Optional[Tuple]:
        """Get document by file path."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, file_path, file_hash, file_size, indexed_at FROM documents WHERE file_path = ?", (file_path,))
        result = cursor.fetchone()
        conn.close()
        return result
    
    @staticmethod
    def get_by_hash(file_hash: str) -> Optional[Tuple]:
        """Get document by file hash."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, file_path, file_hash, file_size, indexed_at FROM documents WHERE file_hash = ?", (file_hash,))
        result = cursor.fetchone()
        conn.close()
        return result
    
    @staticmethod
    def list_all() -> List[Tuple]:
        """List all documents."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, file_path, file_hash, file_size, indexed_at FROM documents ORDER BY indexed_at DESC")
        results = cursor.fetchall()
        conn.close()
        return results
    
    @staticmethod
    def delete(doc_id: int):
        """Delete a document and its chunks."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM documents WHERE id = ?", (doc_id,))
        conn.commit()
        conn.close()

class DocumentChunkModel:
    @staticmethod
    def create(document_id: int, chunk_index: int, content: str):
        """Create a new document chunk."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO document_chunks (document_id, chunk_index, content) VALUES (?, ?, ?)",
            (document_id, chunk_index, content)
        )
        conn.commit()
        conn.close()
    
    @staticmethod
    def get_by_document(document_id: int) -> List[Tuple]:
        """Get all chunks for a document."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, document_id, chunk_index, content FROM document_chunks WHERE document_id = ? ORDER BY chunk_index",
            (document_id,)
        )
        results = cursor.fetchall()
        conn.close()
        return results
    
    @staticmethod
    def get_all() -> List[Tuple]:
        """Get all chunks with document info."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT dc.id, dc.document_id, dc.chunk_index, dc.content, d.file_path
            FROM document_chunks dc
            JOIN documents d ON dc.document_id = d.id
            ORDER BY dc.document_id, dc.chunk_index
        """)
        results = cursor.fetchall()
        conn.close()
        return results

class QueryModel:
    @staticmethod
    def create(query_text: str, result_count: int):
        """Record a query execution."""
        conn = get_connection()
        cursor = conn.cursor()
        executed_at = datetime.now().isoformat()
        cursor.execute(
            "INSERT INTO queries (query_text, executed_at, result_count) VALUES (?, ?, ?)",
            (query_text, executed_at, result_count)
        )
        conn.commit()
        conn.close()
