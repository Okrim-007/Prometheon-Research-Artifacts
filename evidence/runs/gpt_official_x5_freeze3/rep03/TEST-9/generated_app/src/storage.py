import os
import sqlite3
from typing import List
from models import Document, Index, Query

# Document content stored as files, metadata in SQLite

DOCUMENTS_DIR = 'documents'
DB_PATH = 'metadata.db'


def save_document(document: Document) -> None:
    os.makedirs(DOCUMENTS_DIR, exist_ok=True)
    file_path = os.path.join(DOCUMENTS_DIR, f'{document.id}.txt')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(document.content)

    conn = sqlite3.connect(DB_PATH)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            path TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    conn.execute('''
        INSERT OR REPLACE INTO documents (id, title, path, created_at) VALUES (?, ?, ?, ?)
    ''', (document.id, document.title, file_path, document.created_at.isoformat()))
    conn.commit()
    conn.close()


def load_documents() -> List[Document]:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.execute('SELECT id, title, path, created_at FROM documents')
    documents = []
    for row in cursor:
        id_, title, path, created_at_str = row
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        created_at = created_at_str
        try:
            from datetime import datetime
            created_at = datetime.fromisoformat(created_at_str)
        except Exception:
            pass
        documents.append(Document(id=id_, title=title, path=path, content=content, created_at=created_at))
    conn.close()
    return documents


def save_index(conn: sqlite3.Connection, index: Index) -> None:
    # This function is a wrapper to store index entry
    from indexing import store_index_entry
    store_index_entry(conn, index)


def load_index(conn: sqlite3.Connection) -> List[Index]:
    cursor = conn.execute('SELECT id, document_id, vector FROM indexes')
    indexes = []
    for row in cursor:
        id_, document_id, vector_blob = row
        vector = [b / 255.0 for b in vector_blob]
        indexes.append(Index(id=id_, document_id=document_id, vector=vector))
    return indexes


def save_query(conn: sqlite3.Connection, query: Query) -> None:
    conn.execute('''
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY,
            query_text TEXT NOT NULL,
            created_at TEXT NOT NULL,
            result_document_ids TEXT NOT NULL
        )
    ''')
    result_ids_str = ','.join(str(i) for i in query.result_document_ids)
    conn.execute('''
        INSERT OR REPLACE INTO queries (id, query_text, created_at, result_document_ids) VALUES (?, ?, ?, ?)
    ''', (query.id, query.query_text, query.created_at.isoformat(), result_ids_str))
    conn.commit()


def load_queries(conn: sqlite3.Connection) -> List[Query]:
    cursor = conn.execute('SELECT id, query_text, created_at, result_document_ids FROM queries')
    queries = []
    for row in cursor:
        id_, query_text, created_at_str, result_ids_str = row
        from datetime import datetime
        created_at = datetime.fromisoformat(created_at_str)
        result_document_ids = [int(i) for i in result_ids_str.split(',') if i]
        queries.append(Query(id=id_, query_text=query_text, created_at=created_at, result_document_ids=result_document_ids))
    return queries
