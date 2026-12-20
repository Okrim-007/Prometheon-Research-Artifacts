import os
from pathlib import Path
from typing import List, Optional
from src.database import Database
from src.indexer import Indexer
from src.utils import validate_text_file

class DocumentManager:
    def __init__(self, db: Database):
        self.db = db
        self.indexer = Indexer(db)

    def ingest_document(self, file_path: str, title: Optional[str] = None) -> Optional[int]:
        """Ingest a text document into the system."""
        if not validate_text_file(file_path):
            return None
        
        path = Path(file_path)
        if title is None:
            title = path.stem
        
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception:
            return None
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO documents (title, content, file_path) VALUES (?, ?, ?)',
            (title, content, str(path))
        )
        conn.commit()
        doc_id = cursor.lastrowid
        
        self.indexer.build_index(doc_id, content)
        return doc_id

    def list_documents(self) -> List[tuple]:
        """List all documents in the system."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, title, created_at FROM documents ORDER BY created_at DESC')
        return cursor.fetchall()

    def get_document(self, doc_id: int) -> Optional[tuple]:
        """Retrieve a specific document."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, title, content, file_path, created_at FROM documents WHERE id = ?', (doc_id,))
        return cursor.fetchone()

    def delete_document(self, doc_id: int) -> bool:
        """Delete a document and its index."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM documents WHERE id = ?', (doc_id,))
        conn.commit()
        return cursor.rowcount > 0
