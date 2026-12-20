import sqlite3
from typing import List, Tuple, Optional

DB_SCHEMA = '''
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path TEXT NOT NULL,
    snippet TEXT NOT NULL,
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


def store_embedding(db_path: str, file_path: str, snippet: str, embedding: List[float]) -> None:
    conn = sqlite3.connect(db_path)
    try:
        # Store embedding as bytes (float32 array)
        import struct
        embedding_bytes = struct.pack(f'{len(embedding)}f', *embedding)
        conn.execute(
            'INSERT INTO embeddings (file_path, snippet, embedding) VALUES (?, ?, ?)',
            (file_path, snippet, embedding_bytes)
        )
        conn.commit()
    finally:
        conn.close()


def _cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    dot = sum(a*b for a,b in zip(vec1, vec2))
    norm1 = sum(a*a for a in vec1) ** 0.5
    norm2 = sum(b*b for b in vec2) ** 0.5
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (norm1 * norm2)


def search_embeddings(db_path: str, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, str, float]]:
    """Search the database for top_k closest embeddings to the query_embedding.
    Returns a list of tuples (file_path, snippet, similarity_score)."""
    import struct
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute('SELECT file_path, snippet, embedding FROM embeddings')
        results = []
        for file_path, snippet, embedding_bytes in cursor:
            length = len(embedding_bytes) // 4
            embedding = list(struct.unpack(f'{length}f', embedding_bytes))
            sim = _cosine_similarity(query_embedding, embedding)
            results.append((file_path, snippet, sim))
        results.sort(key=lambda x: x[2], reverse=True)
        return results[:top_k]
    finally:
        conn.close()
