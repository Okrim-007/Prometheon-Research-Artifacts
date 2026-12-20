import sqlite3
from typing import Sequence, Iterator, Tuple
import math

DB_PATH = 'embedding_index.db'

# Schema:
# embeddings(id INTEGER PRIMARY KEY AUTOINCREMENT, text_chunk TEXT, embedding BLOB, source_path TEXT)

def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS embeddings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text_chunk TEXT NOT NULL,
            embedding BLOB NOT NULL,
            source_path TEXT NOT NULL
        )
    ''')
    return conn

def store_embedding(text_chunk: str, embedding: Sequence[float], source_path: str) -> None:
    conn = _connect()
    # Store embedding as bytes
    emb_bytes = bytes(int(e * 255) for e in embedding)
    conn.execute('INSERT INTO embeddings (text_chunk, embedding, source_path) VALUES (?, ?, ?)',
                 (text_chunk, emb_bytes, source_path))
    conn.commit()
    conn.close()

def _embedding_from_bytes(b: bytes) -> list[float]:
    return [x / 255.0 for x in b]

def _cosine_similarity(vec1: Sequence[float], vec2: Sequence[float]) -> float:
    dot = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a * a for a in vec1))
    norm2 = math.sqrt(sum(b * b for b in vec2))
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (norm1 * norm2)

def search_embeddings(query_embedding: Sequence[float], top_k: int = 5) -> Iterator[Tuple[str, str, float]]:
    # Returns iterator of (text_chunk, source_path, similarity_score)
    conn = _connect()
    cursor = conn.execute('SELECT text_chunk, embedding, source_path FROM embeddings')
    results = []
    for text_chunk, emb_bytes, source_path in cursor:
        emb = _embedding_from_bytes(emb_bytes)
        sim = _cosine_similarity(query_embedding, emb)
        results.append((text_chunk, source_path, sim))
    conn.close()
    results.sort(key=lambda x: x[2], reverse=True)
    for item in results[:top_k]:
        yield item
