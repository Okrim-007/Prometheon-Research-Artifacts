import sqlite3
import hashlib
import datetime
from src.models import Index
from src.persistence import DatabaseManager

# Simple deterministic vectorization: hash content and convert to bytes

def _vectorize_content(content: str) -> bytes:
    # Use SHA256 hash of content as a deterministic vector
    h = hashlib.sha256(content.encode('utf-8')).digest()
    return h

def create_index(document_id: int, content: str) -> Index:
    vector = _vectorize_content(content)
    created_at = datetime.datetime.utcnow()
    db = DatabaseManager()
    index_id = db.insert_index(document_id=document_id, vector=vector, created_at=created_at)
    db.close()
    return Index(id=index_id, document_id=document_id, vector=vector, created_at=created_at)
