import sqlite3
from typing import List, Tuple, Optional

DB_SCHEMA = '''
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path TEXT NOT NULL,
    embedding BLOB NOT NULL
);
'''

def _serialize_embedding(embedding: List[float]) -> bytes:
    import struct
    return struct.pack(f'{len(embedding)}f', *embedding)

def _deserialize_embedding(blob: bytes) -> List[float]:
    import struct
    count = len(blob) // 4
    return list(struct.unpack(f'{count}f', blob))

def store_embedding(db_path: str, file_path: str, embedding: List[float]) -> None:
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(DB_SCHEMA)
        blob = _serialize_embedding(embedding)
        conn.execute('INSERT INTO embeddings (file_path, embedding) VALUES (?, ?)', (file_path, blob))
        conn.commit()
    finally:
        conn.close()

def search_embeddings(db_path: str, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, float]]:
    # Returns list of (file_path, similarity) sorted descending by similarity
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute('SELECT file_path, embedding FROM embeddings')
        results = []
        for file_path, blob in cursor:
            embedding = _deserialize_embedding(blob)
            sim = _cosine_similarity(query_embedding, embedding)
            results.append((file_path, sim))
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]
    finally:
        conn.close()

def _cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    dot = 0.0
    norm1 = 0.0
    norm2 = 0.0
    for a, b in zip(vec1, vec2):
        dot += a*b
        norm1 += a*a
        norm2 += b*b
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / ((norm1**0.5) * (norm2**0.5))
