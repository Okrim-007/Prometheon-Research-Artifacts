from datetime import datetime
from typing import List, Optional, Dict, Any
from src.database import get_cursor

class DocumentModel:
    @staticmethod
    def create(file_path: str, file_hash: str, file_size: int) -> int:
        """Create a new document record."""
        with get_cursor() as cursor:
            cursor.execute(
                'INSERT INTO documents (file_path, file_hash, file_size, indexed_at) VALUES (?, ?, ?, ?)',
                (file_path, file_hash, file_size, datetime.now().isoformat())
            )
            return cursor.lastrowid
    
    @staticmethod
    def get_by_path(file_path: str) -> Optional[Dict[str, Any]]:
        """Get document by file path."""
        with get_cursor() as cursor:
            cursor.execute('SELECT * FROM documents WHERE file_path = ?', (file_path,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    @staticmethod
    def get_by_hash(file_hash: str) -> Optional[Dict[str, Any]]:
        """Get document by file hash."""
        with get_cursor() as cursor:
            cursor.execute('SELECT * FROM documents WHERE file_hash = ?', (file_hash,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    @staticmethod
    def get_all() -> List[Dict[str, Any]]:
        """Get all documents."""
        with get_cursor() as cursor:
            cursor.execute('SELECT * FROM documents ORDER BY indexed_at DESC')
            return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def delete(document_id: int):
        """Delete a document and its chunks."""
        with get_cursor() as cursor:
            cursor.execute('DELETE FROM documents WHERE id = ?', (document_id,))
    
    @staticmethod
    def delete_by_path(file_path: str):
        """Delete a document by file path."""
        with get_cursor() as cursor:
            cursor.execute('DELETE FROM documents WHERE file_path = ?', (file_path,))
    
    @staticmethod
    def clear_all():
        """Delete all documents."""
        with get_cursor() as cursor:
            cursor.execute('DELETE FROM documents')
    
    @staticmethod
    def count() -> int:
        """Count total documents."""
        with get_cursor() as cursor:
            cursor.execute('SELECT COUNT(*) as count FROM documents')
            return cursor.fetchone()['count']

class DocumentChunkModel:
    @staticmethod
    def create(document_id: int, chunk_index: int, content: str) -> int:
        """Create a new document chunk."""
        with get_cursor() as cursor:
            cursor.execute(
                'INSERT INTO document_chunks (document_id, chunk_index, content) VALUES (?, ?, ?)',
                (document_id, chunk_index, content)
            )
            return cursor.lastrowid
    
    @staticmethod
    def get_by_document(document_id: int) -> List[Dict[str, Any]]:
        """Get all chunks for a document."""
        with get_cursor() as cursor:
            cursor.execute(
                'SELECT * FROM document_chunks WHERE document_id = ? ORDER BY chunk_index',
                (document_id,)
            )
            return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def search_content(query: str) -> List[Dict[str, Any]]:
        """Search chunks by content."""
        with get_cursor() as cursor:
            cursor.execute(
                '''SELECT dc.*, d.file_path 
                   FROM document_chunks dc 
                   JOIN documents d ON dc.document_id = d.id 
                   WHERE dc.content LIKE ?''',
                (f'%{query}%',)
            )
            return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def get_all() -> List[Dict[str, Any]]:
        """Get all chunks with document info."""
        with get_cursor() as cursor:
            cursor.execute(
                '''SELECT dc.*, d.file_path 
                   FROM document_chunks dc 
                   JOIN documents d ON dc.document_id = d.id'''
            )
            return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def count() -> int:
        """Count total chunks."""
        with get_cursor() as cursor:
            cursor.execute('SELECT COUNT(*) as count FROM document_chunks')
            return cursor.fetchone()['count']

class QueryModel:
    @staticmethod
    def create(query_text: str) -> int:
        """Log a query."""
        with get_cursor() as cursor:
            cursor.execute(
                'INSERT INTO queries (query_text, executed_at) VALUES (?, ?)',
                (query_text, datetime.now().isoformat())
            )
            return cursor.lastrowid
    
    @staticmethod
    def get_recent(limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent queries."""
        with get_cursor() as cursor:
            cursor.execute(
                'SELECT * FROM queries ORDER BY executed_at DESC LIMIT ?',
                (limit,)
            )
            return [dict(row) for row in cursor.fetchall()]
