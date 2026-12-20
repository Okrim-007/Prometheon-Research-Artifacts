import os
from pathlib import Path
from typing import List, Optional
from src.database import Database
from src.indexer import Indexer
from src.models import Document

class DocumentManager:
    def __init__(self, db: Database):
        self.db = db
        self.indexer = Indexer(db)
    
    def ingest_document(self, file_path: Path, title: Optional[str] = None) -> int:
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if not title:
            title = file_path.stem
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO documents (title, content)
            VALUES (?, ?)
        ''', (title, content))
        
        document_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        self.indexer.build_index(document_id, content)
        
        return document_id
    
    def list_documents(self) -> List[Document]:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, title, content, created_at FROM documents ORDER BY created_at DESC')
        rows = cursor.fetchall()
        conn.close()
        
        documents = []
        for row in rows:
            documents.append(Document(
                id=row[0],
                title=row[1],
                content=row[2],
                created_at=row[3]
            ))
        
        return documents
    
    def get_document(self, document_id: int) -> Optional[Document]:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, title, content, created_at FROM documents WHERE id = ?', (document_id,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            return None
        
        return Document(
            id=row[0],
            title=row[1],
            content=row[2],
            created_at=row[3]
        )
    
    def delete_document(self, document_id: int) -> bool:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM documents WHERE id = ?', (document_id,))
        conn.commit()
        
        deleted = cursor.rowcount > 0
        conn.close()
        
        return deleted
