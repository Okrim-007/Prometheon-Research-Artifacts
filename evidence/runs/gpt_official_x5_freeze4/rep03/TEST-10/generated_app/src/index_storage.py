import sqlite3
from typing import List, Tuple

DB_SCHEMA = '''
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    reference TEXT NOT NULL,
    vector BLOB NOT NULL
);
'''


def _vector_to_blob(vector: List[float]) -> bytes:
    import struct
    return struct.pack(f'{len(vector)}f', *vector)

def _blob_to_vector(blob: bytes) -> List[float]:
    import struct
    length = len(blob) // 4
    return list(struct.unpack(f'{length}f', blob))

def store_embedding(db_path: str, reference: str, vector: List[float]) -> None:
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(DB_SCHEMA)
        blob = _vector_to_blob(vector)
        conn.execute('INSERT INTO embeddings (reference, vector) VALUES (?, ?)', (reference, blob))
        conn.commit()
    finally:
        conn.close()

def search_embeddings(db_path: str, query_vector: List[float], top_k: int = 5) -> List[Tuple[str, float]]:
    # Returns list of (reference, similarity) sorted descending by similarity
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute('SELECT reference, vector FROM embeddings')
        results = []
        for reference, blob in cursor:
            vector = _blob_to_vector(blob)
            similarity = _cosine_similarity(query_vector, vector)
            results.append((reference, similarity))
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]
    finally:
        conn.close()

def _cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    dot = sum(a*b for a,b in zip(vec1, vec2))
    norm1 = sum(a*a for a in vec1) ** 0.5
    norm2 = sum(b*b for b in vec2) ** 0.5
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (norm1 * norm2)
