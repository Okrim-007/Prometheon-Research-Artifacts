import os
from pathlib import Path
from src.database import Database
from src.indexer import Indexer
from src.utils import validate_text_file, read_file_safe

class DocumentManager:
    def __init__(self, db: Database):
        self.db = db
        self.indexer = Indexer(db)
    
    def ingest_document(self, file_path: str, doc_name: str = None) -> int:
        if not validate_text_file(file_path):
            raise ValueError(f"Invalid file: {file_path}")
        
        content = read_file_safe(file_path)
        if not doc_name:
            doc_name = Path(file_path).stem
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO documents (name, content) VALUES (?, ?)',
            (doc_name, content)
        )
        conn.commit()
        doc_id = cursor.lastrowid
        conn.close()
        
        self.indexer.build_index(doc_id, content)
        return doc_id
    
    def list_documents(self) -> list:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, created_at FROM documents ORDER BY created_at DESC')
        docs = cursor.fetchall()
        conn.close()
        return docs
    
    def get_document(self, doc_id: int) -> tuple:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, content, created_at FROM documents WHERE id = ?', (doc_id,))
        doc = cursor.fetchone()
        conn.close()
        return doc
    
    def delete_document(self, doc_id: int) -> bool:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM documents WHERE id = ?', (doc_id,))
        conn.commit()
        success = cursor.rowcount > 0
        conn.close()
        return success
