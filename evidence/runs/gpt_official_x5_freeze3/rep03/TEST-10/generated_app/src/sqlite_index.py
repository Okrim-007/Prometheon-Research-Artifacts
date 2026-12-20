import sqlite3
from typing import List, Tuple, Optional
import math

DB_SCHEMA = '''
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path TEXT NOT NULL,
    segment_index INTEGER NOT NULL,
    segment_text TEXT NOT NULL,
    embedding BLOB NOT NULL
);
'''


def initialize_database(db_path: str) -> None:
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(DB_SCHEMA)
        conn.commit()
    finally:
        conn.close()


def store_embedding(db_path: str, file_path: str, segment_index: int, segment_text: str, embedding: List[float]) -> None:
    conn = sqlite3.connect(db_path)
    try:
        # Store embedding as bytes: float32 little endian
        import struct
        embedding_bytes = struct.pack(f'<{len(embedding)}f', *embedding)
        conn.execute(
            'INSERT INTO embeddings (file_path, segment_index, segment_text, embedding) VALUES (?, ?, ?, ?)',
            (file_path, segment_index, segment_text, embedding_bytes)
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


def search_nearest_embeddings(db_path: str, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, int, str, float]]:
    # Returns list of tuples: (file_path, segment_index, segment_text, similarity_score)
    import struct
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute('SELECT file_path, segment_index, segment_text, embedding FROM embeddings')
        results = []
        for file_path, segment_index, segment_text, embedding_bytes in cursor:
            embedding = list(struct.unpack(f'<{len(query_embedding)}f', embedding_bytes))
            sim = _cosine_similarity(query_embedding, embedding)
            results.append((file_path, segment_index, segment_text, sim))
        results.sort(key=lambda x: x[3], reverse=True)
        return results[:top_k]
    finally:
        conn.close()
