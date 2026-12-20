from pathlib import Path
from typing import List
from datetime import datetime
import json

from src.database import get_connection, init_database
from src.document_loader import load_document
from src.chunker import chunk_text
from src.embedder import generate_embedding
from src.config import CHUNK_SIZE, CHUNK_OVERLAP, DATABASE_PATH

def index_single_document(file_path: Path) -> None:
    conn = get_connection(DATABASE_PATH)
    cursor = conn.cursor()
    
    try:
        text, file_hash = load_document(file_path)
    except Exception as e:
        print(f"Error loading document {file_path}: {e}")
        return
    
    cursor.execute("SELECT id FROM Document WHERE file_path = ?", (str(file_path),))
    existing = cursor.fetchone()
    
    if existing:
        print(f"Document already indexed: {file_path}")
        return
    
    indexed_at = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO Document (file_path, file_hash, indexed_at) VALUES (?, ?, ?)",
        (str(file_path), file_hash, indexed_at)
    )
    document_id = cursor.lastrowid
    
    chunks = chunk_text(text, CHUNK_SIZE, CHUNK_OVERLAP)
    
    for idx, chunk in enumerate(chunks):
        embedding = generate_embedding(chunk)
        embedding_json = json.dumps(embedding)
        cursor.execute(
            "INSERT INTO DocumentChunk (document_id, chunk_index, content, embedding) VALUES (?, ?, ?, ?)",
            (document_id, idx, chunk, embedding_json)
        )
    
    conn.commit()
    print(f"Indexed {file_path} with {len(chunks)} chunks")

def index_documents(file_paths: List[Path]) -> None:
    init_database(DATABASE_PATH)
    sorted_paths = sorted(file_paths, key=lambda p: str(p))
    
    for file_path in sorted_paths:
        index_single_document(file_path)
