from typing import List, Dict
from pathlib import Path
from src.database import Database
from src.models import Document
from src.indexer import DocumentIndexer
from src.config import Config


class IndexManager:
    """Manages index operations."""
    
    def __init__(self, config: Config):
        self.config = config
        self.db = Database(config)
        self.indexer = DocumentIndexer(config)
    
    def list_documents(self) -> List[Dict]:
        """List all indexed documents."""
        cursor = self.db.conn.cursor()
        cursor.execute(
            """SELECT d.id, d.file_path, d.indexed_at, d.file_size,
                      COUNT(c.id) as chunk_count
               FROM documents d
               LEFT JOIN chunks c ON d.id = c.document_id
               GROUP BY d.id
               ORDER BY d.indexed_at DESC"""
        )
        
        documents = []
        for row in cursor.fetchall():
            documents.append({
                'id': row['id'],
                'file_path': row['file_path'],
                'indexed_at': row['indexed_at'],
                'file_size': row['file_size'],
                'chunk_count': row['chunk_count']
            })
        
        return documents
    
    def remove_document(self, file_path: str) -> bool:
        """Remove a document from the index."""
        cursor = self.db.conn.cursor()
        cursor.execute(
            "DELETE FROM documents WHERE file_path = ?",
            (file_path,)
        )
        self.db.conn.commit()
        return cursor.rowcount > 0
    
    def rebuild_index(self) -> bool:
        """Clear and rebuild the entire index."""
        cursor = self.db.conn.cursor()
        
        # Get all file paths
        cursor.execute("SELECT file_path FROM documents")
        file_paths = [row['file_path'] for row in cursor.fetchall()]
        
        # Clear all data
        cursor.execute("DELETE FROM chunks")
        cursor.execute("DELETE FROM documents")
        self.db.conn.commit()
        
        # Re-index all files
        success_count = 0
        for file_path in file_paths:
            if Path(file_path).exists():
                if self.indexer.index_file(file_path):
                    success_count += 1
        
        return success_count > 0
    
    def get_statistics(self) -> Dict:
        """Get index statistics."""
        cursor = self.db.conn.cursor()
        
        cursor.execute("SELECT COUNT(*) as count FROM documents")
        doc_count = cursor.fetchone()['count']
        
        cursor.execute("SELECT COUNT(*) as count FROM chunks")
        chunk_count = cursor.fetchone()['count']
        
        cursor.execute("SELECT SUM(file_size) as total FROM documents")
        total_size = cursor.fetchone()['total'] or 0
        
        return {
            'document_count': doc_count,
            'chunk_count': chunk_count,
            'total_size_bytes': total_size
        }
