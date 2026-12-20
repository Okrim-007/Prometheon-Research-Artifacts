import sqlite3
from typing import List, Optional, Dict, Any
from src.db import get_connection

class DocumentModel:
    @staticmethod
    def create(filepath: str, content_hash: str) -> int:
        """Create a new document record."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO documents (filepath, content_hash) VALUES (?, ?)',
            (filepath, content_hash)
        )
        doc_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return doc_id
    
    @staticmethod
    def get_by_filepath(filepath: str) -> Optional[Dict[str, Any]]:
        """Get document by filepath."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM documents WHERE filepath = ?', (filepath,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def get_by_hash(content_hash: str) -> Optional[Dict[str, Any]]:
        """Get document by content hash."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM documents WHERE content_hash = ?', (content_hash,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def list_all() -> List[Dict[str, Any]]:
        """List all documents."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM documents ORDER BY indexed_at DESC')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    @staticmethod
    def delete(doc_id: int) -> None:
        """Delete a document and its chunks."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM documents WHERE id = ?', (doc_id,))
        conn.commit()
        conn.close()

class DocumentChunkModel:
    @staticmethod
    def create(document_id: int, chunk_index: int, content: str) -> int:
        """Create a new document chunk."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO document_chunks (document_id, chunk_index, content) VALUES (?, ?, ?)',
            (document_id, chunk_index, content)
        )
        chunk_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return chunk_id
    
    @staticmethod
    def get_by_document(document_id: int) -> List[Dict[str, Any]]:
        """Get all chunks for a document."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT * FROM document_chunks WHERE document_id = ? ORDER BY chunk_index',
            (document_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    @staticmethod
    def search_all() -> List[Dict[str, Any]]:
        """Get all chunks with document info."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT dc.*, d.filepath 
            FROM document_chunks dc
            JOIN documents d ON dc.document_id = d.id
        ''')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

class QueryModel:
    @staticmethod
    def create(query_text: str) -> int:
        """Create a new query record."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO queries (query_text) VALUES (?)', (query_text,))
        query_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return query_id
