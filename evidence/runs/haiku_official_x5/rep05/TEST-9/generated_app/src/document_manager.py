from pathlib import Path
from typing import List, Optional
from src.database import Database
from src.indexer import Indexer
from src.models import Document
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
        
        cursor.execute('''
            INSERT INTO documents (title, content, file_path)
            VALUES (?, ?, ?)
        ''', (title, content, str(path)))
        
        conn.commit()
        doc_id = cursor.lastrowid
        
        word_freq = self.indexer.build_index(doc_id, content)
        self.indexer.persist_index(doc_id, word_freq)
        
        return doc_id

    def list_documents(self) -> List[Document]:
        """List all documents in the system."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, title, content, file_path, created_at FROM documents')
        rows = cursor.fetchall()
        
        documents = []
        for row in rows:
            doc = Document(
                id=row[0],
                title=row[1],
                content=row[2],
                file_path=row[3],
                created_at=row[4]
            )
            documents.append(doc)
        
        return documents

    def delete_document(self, doc_id: int) -> bool:
        """Delete a document and its index."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM documents WHERE id = ?', (doc_id,))
        conn.commit()
        
        return cursor.rowcount > 0
