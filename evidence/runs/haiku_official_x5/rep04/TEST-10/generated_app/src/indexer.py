import os
from pathlib import Path
from typing import List
from src.config import CHUNK_SIZE, SUPPORTED_EXTENSIONS
from src.database import Database
from src.embedder import generate_embedding

def scan_text_files(folder_path: str) -> List[str]:
    """Scan folder for supported text files."""
    files = []
    for ext in SUPPORTED_EXTENSIONS:
        files.extend(Path(folder_path).glob(f'*{ext}'))
    return [str(f) for f in files]

def chunk_text(text: str, chunk_size: int = CHUNK_SIZE) -> List[str]:
    """Split text into overlapping chunks."""
    chunks = []
    words = text.split()
    
    for i in range(0, len(words), chunk_size):
        chunk = ' '.join(words[i:i + chunk_size])
        if chunk.strip():
            chunks.append(chunk)
    
    return chunks

def process_documents(db: Database, folder_path: str) -> int:
    """Index all documents in folder."""
    files = scan_text_files(folder_path)
    total_chunks = 0
    
    for file_path in files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            chunks = chunk_text(content)
            
            for chunk_idx, chunk in enumerate(chunks):
                doc_id = f"{Path(file_path).stem}_{chunk_idx}"
                db.store_document(doc_id, file_path, chunk, chunk_idx)
                
                embedding = generate_embedding(chunk)
                emb_id = f"emb_{doc_id}"
                db.store_embedding(emb_id, doc_id, embedding, chunk)
                
                total_chunks += 1
        
        except Exception as e:
            print(f"Error processing {file_path}: {e}")
    
    db.update_index_metadata('default', len(files), total_chunks)
    return total_chunks

def index_folder(folder_path: str, db: Database) -> int:
    """Main indexing entry point."""
    if not os.path.isdir(folder_path):
        raise ValueError(f"Folder not found: {folder_path}")
    
    return process_documents(db, folder_path)
