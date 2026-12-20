"""Document indexing functionality."""
import os
from pathlib import Path
from typing import List
from src.database import Database
from src.embeddings import generate_embedding
from src.chunker import chunk_text


class Indexer:
    """Handles document indexing operations."""
    
    def __init__(self, db: Database):
        self.db = db
    
    def index_file(self, file_path: Path) -> int:
        """Index a single text file."""
        # Check if already indexed
        if self.db.document_exists(str(file_path)):
            print(f"Skipping already indexed file: {file_path}")
            return 0
        
        # Read file content
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return 0
        
        if not content.strip():
            print(f"Skipping empty file: {file_path}")
            return 0
        
        # Insert document
        doc_id = self.db.insert_document(str(file_path), content)
        
        # Chunk the content
        chunks = chunk_text(content)
        print(f"Processing {len(chunks)} chunks from {file_path.name}")
        
        # Generate embeddings and store chunks
        for idx, chunk in enumerate(chunks):
            embedding = generate_embedding(chunk)
            self.db.insert_chunk(doc_id, chunk, idx, embedding)
        
        return len(chunks)
    
    def index_folder(self, folder_path: Path, extensions: List[str] = None) -> dict:
        """Index all text files in a folder."""
        if extensions is None:
            extensions = ['.txt', '.md', '.py', '.json', '.csv', '.log']
        
        if not folder_path.exists():
            print(f"Error: Folder does not exist: {folder_path}")
            return {'files': 0, 'chunks': 0}
        
        files_indexed = 0
        total_chunks = 0
        
        # Walk through directory
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = Path(root) / file
                
                # Check extension
                if file_path.suffix.lower() in extensions:
                    chunks = self.index_file(file_path)
                    if chunks > 0:
                        files_indexed += 1
                        total_chunks += chunks
        
        return {'files': files_indexed, 'chunks': total_chunks}


def index_folder(folder_path: str) -> dict:
    """Convenience function to index a folder."""
    with Database() as db:
        indexer = Indexer(db)
        return indexer.index_folder(Path(folder_path))
