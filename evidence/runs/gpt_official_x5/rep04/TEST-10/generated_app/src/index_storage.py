import sqlite3
from typing import List, Tuple, Optional

DB_SCHEMA = '''
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path TEXT NOT NULL,
    content TEXT NOT NULL,
    embedding BLOB NOT NULL
);
'''


def initialize_index_db(db_path: str) -> None:
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(DB_SCHEMA)
        conn.commit()
    finally:
        conn.close()


def store_embedding(db_path: str, file_path: str, content: str, embedding: List[float]) -> None:
    conn = sqlite3.connect(db_path)
    try:
        # Store embedding as bytes
        emb_bytes = _float_list_to_bytes(embedding)
        conn.execute(
            'INSERT INTO embeddings (file_path, content, embedding) VALUES (?, ?, ?)',
            (file_path, content, emb_bytes)
        )
        conn.commit()
    finally:
        conn.close()


def search_embeddings(db_path: str, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, str, float]]:
    """Search for top_k closest embeddings to the query_embedding.
    Returns list of tuples (file_path, content, distance)."""
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute('SELECT file_path, content, embedding FROM embeddings')
        results = []
        for file_path, content, emb_bytes in cursor:
            emb = _bytes_to_float_list(emb_bytes)
            dist = _cosine_distance(query_embedding, emb)
            results.append((file_path, content, dist))
        # Sort by distance ascending (closest first)
        results.sort(key=lambda x: x[2])
        return results[:top_k]
    finally:
        conn.close()


def _float_list_to_bytes(floats: List[float]) -> bytes:
    import struct
    return struct.pack(f'{len(floats)}f', *floats)

def _bytes_to_float_list(b: bytes) -> List[float]:
    import struct
    count = len(b) // 4
    return list(struct.unpack(f'{count}f', b))


def _cosine_distance(vec1: List[float], vec2: List[float]) -> float:
    # cosine distance = 1 - cosine similarity
    dot = sum(a*b for a,b in zip(vec1, vec2))
    norm1 = sum(a*a for a in vec1) ** 0.5
    norm2 = sum(b*b for b in vec2) ** 0.5
    if norm1 == 0 or norm2 == 0:
        return 1.0
    cosine_sim = dot / (norm1 * norm2)
    return 1.0 - cosine_sim
