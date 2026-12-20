from typing import List, Optional
from src.database import Database
from src.indexer import Indexer
from src.models import Document
from src.utils import validate_text_file, read_file_content
from pathlib import Path

class DocumentManager:
    def __init__(self, db: Database):
        self.db = db
        self.indexer = Indexer(db)

    def ingest_document(self, filepath: str) -> Optional[Document]:
        """Ingest a document from file."""
        if not validate_text_file(filepath):
            return None
        
        content = read_file_content(filepath)
        if content.startswith("Error"):
            return None
        
        filename = Path(filepath).name
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO documents (filename, content)
                VALUES (?, ?)
            ''', (filename, content))
            conn.commit()
            doc_id = cursor.lastrowid
            
            self.indexer.generate_index(doc_id, content)
            
            return Document(id=doc_id, filename=filename, content=content)
        except sqlite3.IntegrityError:
            return None

    def list_documents(self) -> List[Document]:
        """List all documents."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, filename, content, created_at FROM documents')
        rows = cursor.fetchall()
        
        return [Document(id=row[0], filename=row[1], content=row[2]) for row in rows]

    def delete_document(self, doc_id: int) -> bool:
        """Delete a document by ID."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM documents WHERE id = ?', (doc_id,))
        conn.commit()
        return cursor.rowcount > 0

    def get_document(self, doc_id: int) -> Optional[Document]:
        """Get document by ID."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, filename, content FROM documents WHERE id = ?', (doc_id,))
        row = cursor.fetchone()
        
        if row:
            return Document(id=row[0], filename=row[1], content=row[2])
        return None

import sqlite3
