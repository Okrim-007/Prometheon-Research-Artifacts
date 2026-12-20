import sqlite3
import os
import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), 'data.db')
DOCS_DIR = os.path.join(os.path.dirname(__file__), 'documents')

os.makedirs(DOCS_DIR, exist_ok=True)

_conn = None

def _get_connection():
    global _conn
    if _conn is None:
        _conn = sqlite3.connect(DB_PATH)
        _conn.row_factory = sqlite3.Row
        _initialize_db(_conn)
    return _conn

def _initialize_db(conn):
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            filepath TEXT NOT NULL,
            ingested_at TEXT NOT NULL,
            content TEXT NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS indexes (
            doc_id INTEGER PRIMARY KEY,
            index_data TEXT NOT NULL,
            FOREIGN KEY(doc_id) REFERENCES documents(id)
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT NOT NULL,
            answer TEXT NOT NULL,
            queried_at TEXT NOT NULL
        )
    ''')
    conn.commit()

def save_document(metadata: dict, content: str) -> int:
    conn = _get_connection()
    c = conn.cursor()
    c.execute('''
        INSERT INTO documents (filename, filepath, ingested_at, content) VALUES (?, ?, ?, ?)
    ''', (metadata['filename'], metadata['filepath'], metadata['ingested_at'], content))
    conn.commit()
    return c.lastrowid

def get_documents() -> list[dict]:
    conn = _get_connection()
    c = conn.cursor()
    c.execute('SELECT id, filename, filepath, ingested_at, content FROM documents')
    rows = c.fetchall()
    return [dict(row) for row in rows]

def save_index(doc_id: int, index_data: str) -> None:
    conn = _get_connection()
    c = conn.cursor()
    c.execute('''
        INSERT OR REPLACE INTO indexes (doc_id, index_data) VALUES (?, ?)
    ''', (doc_id, index_data))
    conn.commit()

def get_indexes() -> dict[int, str]:
    conn = _get_connection()
    c = conn.cursor()
    c.execute('SELECT doc_id, index_data FROM indexes')
    rows = c.fetchall()
    return {row['doc_id']: row['index_data'] for row in rows}

def save_query(query: str, answer: str) -> int:
    conn = _get_connection()
    c = conn.cursor()
    queried_at = datetime.datetime.utcnow().isoformat() + 'Z'
    c.execute('''
        INSERT INTO queries (query, answer, queried_at) VALUES (?, ?, ?)
    ''', (query, answer, queried_at))
    conn.commit()
    return c.lastrowid

def get_queries() -> list[dict]:
    conn = _get_connection()
    c = conn.cursor()
    c.execute('SELECT id, query, answer, queried_at FROM queries')
    rows = c.fetchall()
    return [dict(row) for row in rows]
