import sqlite3
from typing import List, Tuple, Optional
import math

DB_SCHEMA = """
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path TEXT NOT NULL,
    chunk_index INTEGER NOT NULL,
    chunk_text TEXT NOT NULL,
    embedding BLOB NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_file_chunk ON embeddings(file_path, chunk_index);
"""


def _vector_to_blob(vec: List[float]) -> bytes:
    import struct
    return struct.pack(f'{len(vec)}f', *vec)

def _blob_to_vector(blob: bytes) -> List[float]:
    import struct
    count = len(blob) // 4
    return list(struct.unpack(f'{count}f', blob))


def store_embedding(db_path: str, file_path: str, chunk_index: int, chunk_text: str, embedding: List[float]) -> None:
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(DB_SCHEMA)
        blob = _vector_to_blob(embedding)
        conn.execute(
            'INSERT INTO embeddings (file_path, chunk_index, chunk_text, embedding) VALUES (?, ?, ?, ?)',
            (file_path, chunk_index, chunk_text, blob)
        )
        conn.commit()
    finally:
        conn.close()


def _cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    dot = sum(a*b for a,b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a*a for a in vec1))
    norm2 = math.sqrt(sum(b*b for b in vec2))
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (norm1 * norm2)


def search_embeddings(db_path: str, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, int, str, float]]:
    """Search the index for top_k most similar embeddings to the query_embedding.
    Returns list of tuples: (file_path, chunk_index, chunk_text, similarity_score)"""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute('SELECT file_path, chunk_index, chunk_text, embedding FROM embeddings')
        results = []
        for file_path, chunk_index, chunk_text, blob in cursor:
            emb = _blob_to_vector(blob)
            sim = _cosine_similarity(query_embedding, emb)
            results.append((file_path, chunk_index, chunk_text, sim))
        results.sort(key=lambda x: x[3], reverse=True)
        return results[:top_k]
    finally:
        conn.close()
