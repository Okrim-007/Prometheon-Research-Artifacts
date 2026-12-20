import sqlite3
from typing import List, Tuple
import os

DB_SCHEMA = '''
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path TEXT UNIQUE NOT NULL,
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

def store_embedding(db_path: str, file_path: str, embedding: List[float]) -> None:
    conn = sqlite3.connect(db_path)
    try:
        # Convert embedding list of floats to bytes
        emb_bytes = float_list_to_bytes(embedding)
        conn.execute(
            'INSERT OR REPLACE INTO embeddings (file_path, embedding) VALUES (?, ?)',
            (file_path, emb_bytes)
        )
        conn.commit()
    finally:
        conn.close()

def search_nearest_embeddings(db_path: str, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, float]]:
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute('SELECT file_path, embedding FROM embeddings')
        results = []
        for file_path, emb_bytes in cursor:
            emb = bytes_to_float_list(emb_bytes)
            dist = euclidean_distance(query_embedding, emb)
            results.append((file_path, dist))
        # Sort by distance ascending
        results.sort(key=lambda x: x[1])
        return results[:top_k]
    finally:
        conn.close()

# Helper functions
import struct

def float_list_to_bytes(floats: List[float]) -> bytes:
    # Pack floats as double precision (8 bytes each)
    return struct.pack(f'{len(floats)}d', *floats)

def bytes_to_float_list(b: bytes) -> List[float]:
    count = len(b) // 8
    return list(struct.unpack(f'{count}d', b))

def euclidean_distance(a: List[float], b: List[float]) -> float:
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5
