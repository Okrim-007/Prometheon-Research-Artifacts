import hashlib
from pathlib import Path
from datetime import datetime
from typing import List, Tuple
from src.database import get_connection, init_db
from src.models import Document, DocumentChunk


CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[Tuple[str, int, int]]:
    """Split text into overlapping chunks."""
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk_content = text[start:end]
        chunks.append((chunk_content, start, end))
        start += chunk_size - overlap
    
    return chunks


def index_file(filepath: Path) -> int:
    """Index a single file and return document ID."""
    init_db()
    
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    
    content = filepath.read_text(encoding='utf-8', errors='ignore')
    content_hash = hashlib.sha256(content.encode('utf-8')).hexdigest()
    size_bytes = filepath.stat().st_size
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id FROM documents WHERE filepath = ?",
        (str(filepath.absolute()),)
    )
    existing = cursor.fetchone()
    
    if existing:
        doc_id = existing[0]
        cursor.execute("DELETE FROM chunks WHERE document_id = ?", (doc_id,))
        cursor.execute(
            "UPDATE documents SET indexed_at = ?, content_hash = ?, size_bytes = ? WHERE id = ?",
            (datetime.now().isoformat(), content_hash, size_bytes, doc_id)
        )
    else:
        cursor.execute(
            "INSERT INTO documents (filepath, filename, indexed_at, content_hash, size_bytes) VALUES (?, ?, ?, ?, ?)",
            (str(filepath.absolute()), filepath.name, datetime.now().isoformat(), content_hash, size_bytes)
        )
        doc_id = cursor.lastrowid
    
    chunks = chunk_text(content)
    for idx, (chunk_content, char_start, char_end) in enumerate(chunks):
        cursor.execute(
            "INSERT INTO chunks (document_id, chunk_index, content, char_start, char_end) VALUES (?, ?, ?, ?, ?)",
            (doc_id, idx, chunk_content, char_start, char_end)
        )
    
    conn.commit()
    conn.close()
    
    return doc_id


def index_documents(paths: List[Path]) -> List[int]:
    """Index multiple documents and return list of document IDs."""
    doc_ids = []
    for path in paths:
        if path.is_file():
            doc_id = index_file(path)
            doc_ids.append(doc_id)
        elif path.is_dir():
            for file_path in path.rglob('*.txt'):
                doc_id = index_file(file_path)
                doc_ids.append(doc_id)
    return doc_ids
