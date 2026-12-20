import hashlib
from pathlib import Path
from src.database import get_connection, close_connection
from src.chunking import chunk_text, compute_chunk_hash

def ingest_document(title, content):
    content_hash = hashlib.sha256(content.encode()).hexdigest()
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            'INSERT INTO documents (title, content, content_hash) VALUES (?, ?, ?)',
            (title, content, content_hash)
        )
        document_id = cursor.lastrowid
        
        chunks = chunk_text(content)
        for idx, chunk in enumerate(chunks):
            chunk_hash = compute_chunk_hash(chunk)
            cursor.execute(
                'INSERT INTO chunks (document_id, chunk_index, chunk_text, chunk_hash) VALUES (?, ?, ?, ?)',
                (document_id, idx, chunk, chunk_hash)
            )
        
        conn.commit()
        return document_id
    except sqlite3.IntegrityError:
        return None
    finally:
        close_connection(conn)

def list_documents():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, created_at FROM documents ORDER BY created_at DESC')
    docs = cursor.fetchall()
    close_connection(conn)
    return docs

def get_document_by_id(doc_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, content, created_at FROM documents WHERE id = ?', (doc_id,))
    doc = cursor.fetchone()
    close_connection(conn)
    return doc

def delete_document(doc_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM documents WHERE id = ?', (doc_id,))
    conn.commit()
    close_connection(conn)

import sqlite3
