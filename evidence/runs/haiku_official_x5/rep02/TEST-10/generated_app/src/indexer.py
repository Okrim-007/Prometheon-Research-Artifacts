import os
from pathlib import Path
from typing import List
from src.database import Database
from src.embedder import generate_embedding
from src.config import CHUNK_SIZE, SUPPORTED_EXTENSIONS
import uuid

def scan_text_files(folder_path: str) -> List[str]:
    """Scan folder for supported text files."""
    files = []
    for ext in SUPPORTED_EXTENSIONS:
        files.extend(Path(folder_path).glob(f'*{ext}'))
    return [str(f) for f in files]

def chunk_text(text: str, chunk_size: int = CHUNK_SIZE) -> List[str]:
    """Split text into overlapping chunks."""
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunk = text[i:i + chunk_size]
        if chunk.strip():
            chunks.append(chunk)
    return chunks

def process_documents(file_paths: List[str], db: Database):
    """Process documents: read, chunk, embed, and store."""
    total_chunks = 0
    
    for file_path in file_paths:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            chunks = chunk_text(content)
            
            for chunk_idx, chunk in enumerate(chunks):
                doc_id = f"{Path(file_path).stem}_{chunk_idx}"
                db.store_document(doc_id, file_path, chunk, chunk_idx)
                
                embedding = generate_embedding(chunk)
                emb_id = str(uuid.uuid4())
                db.store_embedding(emb_id, doc_id, embedding, chunk)
                
                total_chunks += 1
        except Exception as e:
            print(f"Error processing {file_path}: {e}")
    
    return total_chunks

def index_folder(folder_path: str, index_name: str = 'default'):
    """Index all documents in a folder."""
    if not os.path.isdir(folder_path):
        print(f"Folder not found: {folder_path}")
        return
    
    db = Database()
    files = scan_text_files(folder_path)
    
    if not files:
        print(f"No supported files found in {folder_path}")
        return
    
    print(f"Indexing {len(files)} files...")
    chunk_count = process_documents(files, db)
    db.update_index_metadata(index_name, len(files), chunk_count)
    print(f"Indexed {len(files)} files into {chunk_count} chunks")
