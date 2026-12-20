import os
from pathlib import Path
from datetime import datetime
from typing import List, Optional
from src.database import Database
from src.models import Document, Chunk
from src.text_processor import chunk_text, extract_keywords, compute_hash
from src.config import Config


class DocumentIndexer:
    """Handles document indexing operations."""
    
    def __init__(self, config: Config):
        self.config = config
        self.db = Database(config)
        
    def index_file(self, file_path: str) -> bool:
        """Index a single file."""
        path = Path(file_path)
        
        if not path.exists() or not path.is_file():
            return False
        
        # Read file content
        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception:
            return False
        
        if not content.strip():
            return False
        
        # Compute hash
        content_hash = compute_hash(content)
        file_size = path.stat().st_size
        
        # Check if already indexed with same hash
        cursor = self.db.conn.cursor()
        cursor.execute(
            "SELECT id, content_hash FROM documents WHERE file_path = ?",
            (str(path.absolute()),)
        )
        existing = cursor.fetchone()
        
        if existing and existing['content_hash'] == content_hash:
            return True  # Already indexed, no changes
        
        # Remove old document if exists
        if existing:
            cursor.execute("DELETE FROM documents WHERE id = ?", (existing['id'],))
        
        # Insert document
        cursor.execute(
            """INSERT INTO documents (file_path, content_hash, indexed_at, file_size)
               VALUES (?, ?, ?, ?)""",
            (str(path.absolute()), content_hash, datetime.now(), file_size)
        )
        document_id = cursor.lastrowid
        
        # Chunk and index content
        chunks = chunk_text(content, self.config.chunk_size, self.config.chunk_overlap)
        
        for idx, chunk_content in enumerate(chunks):
            keywords = extract_keywords(chunk_content)
            cursor.execute(
                """INSERT INTO chunks (document_id, chunk_index, content, keywords)
                   VALUES (?, ?, ?, ?)""",
                (document_id, idx, chunk_content, keywords)
            )
        
        self.db.conn.commit()
        return True
    
    def index_directory(self, directory_path: str, recursive: bool = True) -> dict:
        """Index all text files in a directory."""
        path = Path(directory_path)
        
        if not path.exists() or not path.is_dir():
            return {'success': 0, 'failed': 0, 'skipped': 0}
        
        stats = {'success': 0, 'failed': 0, 'skipped': 0}
        
        # Supported text extensions
        text_extensions = {'.txt', '.md', '.py', '.js', '.html', '.css', '.json', '.xml', '.csv'}
        
        if recursive:
            files = path.rglob('*')
        else:
            files = path.glob('*')
        
        for file_path in files:
            if file_path.is_file() and file_path.suffix.lower() in text_extensions:
                if self.index_file(str(file_path)):
                    stats['success'] += 1
                else:
                    stats['failed'] += 1
        
        return stats
