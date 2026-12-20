import sqlite3
from typing import List, Tuple, Optional


DB_SCHEMA = '''
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path TEXT NOT NULL,
    chunk_start INTEGER NOT NULL,
    chunk_end INTEGER NOT NULL,
    chunk_text TEXT NOT NULL,
    embedding BLOB NOT NULL
);
'''


def initialize_database(db_path: str) -> None:
    conn = sqlite3.connect(db_path)
    with conn:
        conn.executescript(DB_SCHEMA)
    conn.close()


def store_embedding(db_path: str, file_path: str, chunk_start: int, chunk_end: int, chunk_text: str, embedding: List[float]) -> None:
    conn = sqlite3.connect(db_path)
    with conn:
        # Store embedding as bytes
        emb_bytes = bytes(int(e * 255) for e in embedding)
        conn.execute(
            'INSERT INTO embeddings (file_path, chunk_start, chunk_end, chunk_text, embedding) VALUES (?, ?, ?, ?, ?)',
            (file_path, chunk_start, chunk_end, chunk_text, emb_bytes)
        )
    conn.close()


def _embedding_distance(e1: bytes, e2: List[float]) -> float:
    # Convert e1 bytes to floats
    e1_floats = [b / 255.0 for b in e1]
    # Compute Euclidean distance
    dist = 0.0
    for a, b in zip(e1_floats, e2):
        dist += (a - b) ** 2
    return dist ** 0.5


def search_embeddings(db_path: str, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, int, int, str, float]]:
    """Search the database for top_k closest embeddings to the query_embedding.

    Returns a list of tuples (file_path, chunk_start, chunk_end, chunk_text, distance).
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('SELECT file_path, chunk_start, chunk_end, chunk_text, embedding FROM embeddings')
    results = []
    for file_path, chunk_start, chunk_end, chunk_text, emb_bytes in cursor.fetchall():
        dist = _embedding_distance(emb_bytes, query_embedding)
        results.append((file_path, chunk_start, chunk_end, chunk_text, dist))
    conn.close()
    results.sort(key=lambda x: x[4])
    return results[:top_k]
