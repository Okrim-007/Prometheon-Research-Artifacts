import os
from pathlib import Path
from typing import List
from src.models import Document, Chunk
from src.text_processor import chunk_text, extract_keywords, compute_hash
from src.database import get_connection
from src.config import get_config


class DocumentIndexer:
    """Document indexing manager."""
    
    def __init__(self):
        self.config = get_config()
    
    def index_file(self, file_path):
        """Index a single file."""
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        if not path.is_file():
            raise ValueError(f"Not a file: {file_path}")
        
        # Read file content
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            # Try with different encoding
            try:
                with open(path, 'r', encoding='latin-1') as f:
                    content = f.read()
            except Exception as e:
                raise ValueError(f"Cannot read file {file_path}: {e}")
        
        # Compute hash
        file_hash = compute_hash(content)
        file_size = len(content)
        
        # Check if already indexed
        existing_doc = Document.get_by_path(str(path.absolute()))
        if existing_doc and existing_doc.hash == file_hash:
            return existing_doc.id, 0  # Already indexed, no changes
        
        # Delete old version if exists
        if existing_doc:
            Document.delete(existing_doc.id)
        
        # Create document record
        doc_id = Document.create(str(path.absolute()), file_hash, file_size)
        
        # Chunk the content
        chunks = chunk_text(content, self.config.chunk_size, self.config.chunk_overlap)
        
        # Index each chunk
        chunk_count = 0
        for idx, chunk_content in enumerate(chunks):
            keywords = extract_keywords(chunk_content)
            keywords_str = ' '.join(keywords)
            Chunk.create(doc_id, idx, chunk_content, keywords_str)
            chunk_count += 1
        
        return doc_id, chunk_count
    
    def index_directory(self, dir_path, recursive=True, extensions=None):
        """Index all files in a directory."""
        path = Path(dir_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Directory not found: {dir_path}")
        
        if not path.is_dir():
            raise ValueError(f"Not a directory: {dir_path}")
        
        if extensions is None:
            extensions = ['.txt', '.md', '.py', '.js', '.html', '.css', '.json', '.xml', '.csv']
        
        indexed_files = []
        errors = []
        
        # Collect files
        if recursive:
            files = [f for f in path.rglob('*') if f.is_file()]
        else:
            files = [f for f in path.iterdir() if f.is_file()]
        
        # Filter by extension
        files = [f for f in files if f.suffix.lower() in extensions]
        
        # Index each file
        for file_path in files:
            try:
                doc_id, chunk_count = self.index_file(file_path)
                indexed_files.append((str(file_path), doc_id, chunk_count))
            except Exception as e:
                errors.append((str(file_path), str(e)))
        
        return indexed_files, errors


def index_directory(dir_path, recursive=True, extensions=None):
    """Convenience function to index a directory."""
    indexer = DocumentIndexer()
    return indexer.index_directory(dir_path, recursive, extensions)


def index_file(file_path):
    """Convenience function to index a file."""
    indexer = DocumentIndexer()
    return indexer.index_file(file_path)
