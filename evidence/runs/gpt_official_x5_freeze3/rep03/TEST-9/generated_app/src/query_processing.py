import sqlite3
from typing import List, Optional
from indexing import generate_content_vector
from document_ingestion import Document
from models import Query
import math


def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    dot = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a * a for a in vec1))
    norm2 = math.sqrt(sum(b * b for b in vec2))
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (norm1 * norm2)


def process_query(db_path: str, query_text: str, top_k: int = 3) -> Query:
    conn = sqlite3.connect(db_path)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS indexes (
            id INTEGER PRIMARY KEY,
            document_id INTEGER NOT NULL,
            vector BLOB NOT NULL
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            path TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    conn.commit()

    # Generate vector for query
    query_vector = generate_content_vector(query_text)

    # Load all indexes
    cursor = conn.execute('SELECT id, document_id, vector FROM indexes')
    similarities = []
    for row in cursor:
        idx_id, doc_id, vector_blob = row
        vector = [b / 255.0 for b in vector_blob]
        sim = cosine_similarity(query_vector, vector)
        similarities.append((doc_id, sim))

    # Sort by similarity descending
    similarities.sort(key=lambda x: x[1], reverse=True)

    # Pick top_k document ids
    top_docs = [doc_id for doc_id, _ in similarities[:top_k]]

    # Create Query object
    from datetime import datetime
    query = Query(
        id=1,  # For simplicity, fixed id
        query_text=query_text,
        created_at=datetime.now(),
        result_document_ids=top_docs
    )

    # Save query
    conn.execute('''
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY,
            query_text TEXT NOT NULL,
            created_at TEXT NOT NULL,
            result_document_ids TEXT NOT NULL
        )
    ''')
    result_ids_str = ','.join(str(i) for i in top_docs)
    conn.execute('''
        INSERT OR REPLACE INTO queries (id, query_text, created_at, result_document_ids) VALUES (?, ?, ?, ?)
    ''', (query.id, query.query_text, query.created_at.isoformat(), result_ids_str))
    conn.commit()
    conn.close()

    return query
