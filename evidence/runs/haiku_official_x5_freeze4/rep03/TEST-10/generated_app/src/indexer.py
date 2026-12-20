from pathlib import Path
import os
from src.database import Database
from src.embedder import Embedder
from src.chunker import chunk_text

class Indexer:
    def __init__(self, db=None):
        self.db = db or Database()
        self.embedder = Embedder()
    
    def index_folder(self, folder_path, extensions=None):
        if extensions is None:
            extensions = ['.txt', '.md', '.py', '.json']
        
        folder = Path(folder_path)
        if not folder.exists():
            return 0
        
        indexed_count = 0
        for file_path in folder.rglob('*'):
            if file_path.is_file() and file_path.suffix.lower() in extensions:
                try:
                    content = file_path.read_text(encoding='utf-8', errors='ignore')
                    doc_id = self.db.add_document(file_path, content)
                    
                    chunks = chunk_text(content)
                    for idx, chunk in enumerate(chunks):
                        embedding = self.embedder.generate_embedding(chunk)
                        self.db.add_chunk(doc_id, chunk, idx, embedding)
                    
                    indexed_count += 1
                except Exception as e:
                    print(f"Error indexing {file_path}: {e}")
        
        return indexed_count
    
    def get_index_status(self):
        cursor = self.db.conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM documents')
        doc_count = cursor.fetchone()[0]
        cursor.execute('SELECT COUNT(*) FROM chunks')
        chunk_count = cursor.fetchone()[0]
        return {'documents': doc_count, 'chunks': chunk_count}

def index_folder(folder_path, extensions=None):
    indexer = Indexer()
    return indexer.index_folder(folder_path, extensions)

def get_index_status():
    indexer = Indexer()
    return indexer.get_index_status()
