"""Document indexing logic."""
import os
from pathlib import Path
from datetime import datetime
from typing import List, Optional

from src.database import DatabaseManager
from src.models import Document, Chunk
from src.text_processor import chunk_text, extract_keywords, compute_hash
from src.config import Config


class DocumentIndexer:
    """Handles document indexing operations."""
    
    def __init__(self, config: Config):
        self.config = config
        self.db_manager = DatabaseManager(config)
    
    def index_file(self, file_path: str) -> Optional[Document]:
        """Index a single file.
        
        Args:
            file_path: Path to the file to index
            
        Returns:
            Document object if successful, None otherwise
        """
        path = Path(file_path)
        
        if not path.exists():
            print(f"Error: File not found: {file_path}")
            return None
        
        if not path.is_file():
            print(f"Error: Not a file: {file_path}")
            return None
        
        # Read file content
        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception as e:
            print(f"Error reading file {file_path}: {e}")
            return None
        
        if not content.strip():
            print(f"Warning: File is empty: {file_path}")
            return None
        
        # Compute hash
        content_hash = compute_hash(content)
        
        # Check if already indexed
        with self.db_manager.get_connection() as conn:
            cursor = conn.execute(
                "SELECT id FROM documents WHERE path = ? AND hash = ?",
                (str(path.absolute()), content_hash)
            )
            existing = cursor.fetchone()
            
            if existing:
                print(f"Document already indexed: {file_path}")
                return None
            
            # Remove old version if path exists with different hash
            conn.execute("DELETE FROM documents WHERE path = ?", (str(path.absolute()),))
            
            # Insert document
            cursor = conn.execute(
                "INSERT INTO documents (path, hash) VALUES (?, ?)",
                (str(path.absolute()), content_hash)
            )
            doc_id = cursor.lastrowid
            
            # Chunk and index content
            chunks = chunk_text(content, self.config.chunk_size, self.config.chunk_overlap)
            
            for idx, chunk_content in enumerate(chunks):
                keywords = extract_keywords(chunk_content)
                keywords_str = ' '.join(keywords)
                
                conn.execute(
                    "INSERT INTO chunks (document_id, content, chunk_index, keywords) VALUES (?, ?, ?, ?)",
                    (doc_id, chunk_content, idx, keywords_str)
                )
            
            # Update chunk count
            conn.execute(
                "UPDATE documents SET chunk_count = ? WHERE id = ?",
                (len(chunks), doc_id)
            )
            
            conn.commit()
            
            print(f"Indexed: {file_path} ({len(chunks)} chunks)")
            
            return Document(
                id=doc_id,
                path=str(path.absolute()),
                hash=content_hash,
                indexed_at=datetime.now(),
                chunk_count=len(chunks)
            )
    
    def index_directory(self, dir_path: str, recursive: bool = False) -> List[Document]:
        """Index all text files in a directory.
        
        Args:
            dir_path: Path to the directory
            recursive: Whether to index subdirectories
            
        Returns:
            List of indexed documents
        """
        path = Path(dir_path)
        
        if not path.exists() or not path.is_dir():
            print(f"Error: Invalid directory: {dir_path}")
            return []
        
        documents = []
        pattern = '**/*' if recursive else '*'
        
        for file_path in path.glob(pattern):
            if file_path.is_file() and file_path.suffix.lower() in ['.txt', '.md', '.py', '.json', '.csv', '.log']:
                doc = self.index_file(str(file_path))
                if doc:
                    documents.append(doc)
        
        return documents
    
    def remove_document(self, doc_id: int) -> bool:
        """Remove a document from the index.
        
        Args:
            doc_id: Document ID to remove
            
        Returns:
            True if successful
        """
        with self.db_manager.get_connection() as conn:
            conn.execute("DELETE FROM documents WHERE id = ?", (doc_id,))
            conn.commit()
            return True
    
    def rebuild_index(self) -> int:
        """Rebuild the entire index by re-indexing all documents.
        
        Returns:
            Number of documents re-indexed
        """
        # Get all document paths
        with self.db_manager.get_connection() as conn:
            cursor = conn.execute("SELECT path FROM documents")
            paths = [row['path'] for row in cursor.fetchall()]
        
        # Clear index
        with self.db_manager.get_connection() as conn:
            conn.execute("DELETE FROM documents")
            conn.commit()
        
        # Re-index
        count = 0
        for path in paths:
            if Path(path).exists():
                if self.index_file(path):
                    count += 1
        
        return count
