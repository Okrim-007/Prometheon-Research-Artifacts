import sqlite3
import os
from typing import Optional, List, Tuple

DB_PATH = os.path.join(os.path.dirname(__file__), 'embeddings.db')
TEXT_FILES_DIR = os.path.join(os.path.dirname(__file__), 'text_files')


def _get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


def _initialize_db():
    conn = _get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS text_files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path TEXT UNIQUE NOT NULL,
            last_modified REAL NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS embeddings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text_file_id INTEGER NOT NULL,
            chunk_index INTEGER NOT NULL,
            embedding BLOB NOT NULL,
            chunk_text TEXT NOT NULL,
            FOREIGN KEY(text_file_id) REFERENCES text_files(id) ON DELETE CASCADE,
            UNIQUE(text_file_id, chunk_index)
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query_text TEXT NOT NULL,
            query_embedding BLOB NOT NULL,
            timestamp REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


_initialize_db()


def save_text_file_metadata(path: str, last_modified: float) -> int:
    conn = _get_connection()
    c = conn.cursor()
    c.execute('INSERT OR IGNORE INTO text_files (path, last_modified) VALUES (?, ?)', (path, last_modified))
    c.execute('UPDATE text_files SET last_modified = ? WHERE path = ?', (last_modified, path))
    conn.commit()
    c.execute('SELECT id FROM text_files WHERE path = ?', (path,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else -1


def save_embedding(text_file_id: int, chunk_index: int, embedding: list[float], chunk_text: str) -> None:
    conn = _get_connection()
    c = conn.cursor()
    # Store embedding as bytes: convert list of floats to bytes
    import struct
    emb_bytes = struct.pack(f'{len(embedding)}f', *embedding)
    c.execute('''
        INSERT OR REPLACE INTO embeddings (text_file_id, chunk_index, embedding, chunk_text)
        VALUES (?, ?, ?, ?)
    ''', (text_file_id, chunk_index, emb_bytes, chunk_text))
    conn.commit()
    conn.close()


def get_text_file_content(path: str) -> Optional[str]:
    full_path = os.path.join(TEXT_FILES_DIR, path)
    if not os.path.isfile(full_path):
        return None
    with open(full_path, 'r', encoding='utf-8') as f:
        return f.read()


def get_embeddings() -> list[Tuple[int, int, list[float], str]]:
    """Return list of tuples: (text_file_id, chunk_index, embedding vector, chunk_text)"""
    conn = _get_connection()
    c = conn.cursor()
    c.execute('SELECT text_file_id, chunk_index, embedding, chunk_text FROM embeddings')
    rows = c.fetchall()
    conn.close()
    import struct
    result = []
    for text_file_id, chunk_index, emb_bytes, chunk_text in rows:
        length = len(emb_bytes) // 4
        embedding = list(struct.unpack(f'{length}f', emb_bytes))
        result.append((text_file_id, chunk_index, embedding, chunk_text))
    return result


def save_query(query_text: str, query_embedding: list[float], timestamp: float) -> None:
    conn = _get_connection()
    c = conn.cursor()
    import struct
    emb_bytes = struct.pack(f'{len(query_embedding)}f', *query_embedding)
    c.execute('INSERT INTO queries (query_text, query_embedding, timestamp) VALUES (?, ?, ?)',
              (query_text, emb_bytes, timestamp))
    conn.commit()
    conn.close()


def get_relevant_chunks(query_embedding: list[float], top_k: int = 5) -> list[Tuple[str, float]]:
    """Return top_k chunks with highest cosine similarity to query_embedding.

    Returns list of tuples: (chunk_text, similarity)
    """
    import math

    def cosine_similarity(a: list[float], b: list[float]) -> float:
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = math.sqrt(sum(x * x for x in a))
        norm_b = math.sqrt(sum(y * y for y in b))
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot / (norm_a * norm_b)

    embeddings = get_embeddings()
    scored = []
    for _, _, emb, chunk_text in embeddings:
        sim = cosine_similarity(query_embedding, emb)
        scored.append((chunk_text, sim))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:top_k]
