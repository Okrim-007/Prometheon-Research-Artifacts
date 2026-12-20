import sqlite3
from typing import List, Tuple, Optional

DB_SCHEMA = '''
CREATE TABLE IF NOT EXISTS embeddings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text_segment TEXT NOT NULL,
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

def store_embedding(db_path: str, text_segment: str, embedding: List[float]) -> None:
    conn = sqlite3.connect(db_path)
    try:
        emb_bytes = bytes(float_to_bytes(f) for f in embedding)
        # We store embedding as blob of floats in 4 bytes each
        emb_blob = float_list_to_blob(embedding)
        conn.execute('INSERT INTO embeddings (text_segment, embedding) VALUES (?, ?)', (text_segment, emb_blob))
        conn.commit()
    finally:
        conn.close()

def search_embeddings(db_path: str, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, float]]:
    # Return top_k text segments with smallest Euclidean distance to query_embedding
    conn = sqlite3.connect(db_path)
    try:
        cursor = conn.execute('SELECT text_segment, embedding FROM embeddings')
        results = []
        for text_segment, emb_blob in cursor:
            emb = blob_to_float_list(emb_blob)
            dist = euclidean_distance(emb, query_embedding)
            results.append((text_segment, dist))
        results.sort(key=lambda x: x[1])
        return results[:top_k]
    finally:
        conn.close()

# Helper functions for float list to blob and back
import struct

def float_list_to_blob(floats: List[float]) -> bytes:
    return struct.pack(f'{len(floats)}f', *floats)

def blob_to_float_list(blob: bytes) -> List[float]:
    count = len(blob) // 4
    return list(struct.unpack(f'{count}f', blob))

def euclidean_distance(a: List[float], b: List[float]) -> float:
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5
