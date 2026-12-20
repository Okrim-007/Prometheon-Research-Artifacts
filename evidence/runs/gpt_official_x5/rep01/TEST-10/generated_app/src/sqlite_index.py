import sqlite3
from typing import List, Tuple, Optional

DB_SCHEMA = '''
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT NOT NULL,
    embedding BLOB NOT NULL
);
'''


def _vector_to_blob(vector: List[float]) -> bytes:
    import struct
    return struct.pack(f'{len(vector)}f', *vector)

def _blob_to_vector(blob: bytes) -> List[float]:
    import struct
    count = len(blob) // 4
    return list(struct.unpack(f'{count}f', blob))


def store_embedding(db_path: str, path: str, embedding: List[float]) -> None:
    """Store or update the embedding vector for a given file path."""
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(DB_SCHEMA)
        blob = _vector_to_blob(embedding)
        # Upsert by deleting old entry if exists
        conn.execute('DELETE FROM embeddings WHERE path = ?', (path,))
        conn.execute('INSERT INTO embeddings (path, embedding) VALUES (?, ?)', (path, blob))
        conn.commit()
    finally:
        conn.close()


def search_embeddings(db_path: str, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, float]]:
    """Search the database for top_k closest embeddings to the query_embedding.

    Returns a list of tuples (path, similarity_score) sorted by descending similarity.
    Similarity is cosine similarity.
    """
    import math

    def cosine_similarity(v1: List[float], v2: List[float]) -> float:
        dot = sum(a * b for a, b in zip(v1, v2))
        norm1 = math.sqrt(sum(a * a for a in v1))
        norm2 = math.sqrt(sum(b * b for b in v2))
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return dot / (norm1 * norm2)

    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute('SELECT path, embedding FROM embeddings')
        results = []
        for path, blob in cursor:
            emb = _blob_to_vector(blob)
            sim = cosine_similarity(query_embedding, emb)
            results.append((path, sim))
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]
    finally:
        conn.close()
