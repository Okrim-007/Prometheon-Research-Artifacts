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


def initialize_database(db_path: str) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute(DB_SCHEMA)
        conn.commit()


def store_embedding(db_path: str, file_path: str, content: str, embedding: List[float]) -> None:
    # Store embedding as bytes
    embedding_bytes = bytes(int(e * 255) for e in embedding)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            'INSERT INTO embeddings (file_path, content, embedding) VALUES (?, ?, ?)',
            (file_path, content, embedding_bytes)
        )
        conn.commit()


def _embedding_distance(e1: List[float], e2: List[float]) -> float:
    # Euclidean distance
    return sum((a - b) ** 2 for a, b in zip(e1, e2)) ** 0.5


def _bytes_to_embedding(b: bytes) -> List[float]:
    return [byte / 255.0 for byte in b]


def search_embeddings(db_path: str, query_embedding: List[float], top_k: int = 3) -> List[Tuple[str, str, float]]:
    # Returns list of tuples (file_path, content, distance)
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute('SELECT file_path, content, embedding FROM embeddings')
        results = []
        for file_path, content, embedding_bytes in cursor:
            embedding = _bytes_to_embedding(embedding_bytes)
            dist = _embedding_distance(query_embedding, embedding)
            results.append((file_path, content, dist))
        results.sort(key=lambda x: x[2])
        return results[:top_k]
