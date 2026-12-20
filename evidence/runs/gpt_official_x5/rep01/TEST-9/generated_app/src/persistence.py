import sqlite3
import os
import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'index.db')
DOCS_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'documents')

os.makedirs(DOCS_DIR, exist_ok=True)
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

_conn = None

def _get_connection():
    global _conn
    if _conn is None:
        _conn = sqlite3.connect(DB_PATH, detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES)
        _conn.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT UNIQUE NOT NULL,
                path TEXT NOT NULL,
                size INTEGER NOT NULL,
                modified TIMESTAMP NOT NULL,
                ingested_at TIMESTAMP NOT NULL
            )
        ''')
        _conn.execute('''
            CREATE TABLE IF NOT EXISTS index_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                term TEXT NOT NULL,
                frequency INTEGER NOT NULL,
                FOREIGN KEY(document_id) REFERENCES documents(id)
            )
        ''')
        _conn.execute('''
            CREATE TABLE IF NOT EXISTS queries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                query_text TEXT NOT NULL,
                queried_at TIMESTAMP NOT NULL
            )
        ''')
        _conn.commit()
    return _conn


def store_document(metadata: dict, content: str) -> int:
    """Store document metadata and content. Returns document id."""
    conn = _get_connection()
    # Save content to file
    doc_path = os.path.join(DOCS_DIR, metadata['filename'])
    with open(doc_path, 'w', encoding='utf-8') as f:
        f.write(content)
    # Insert or replace metadata
    cursor = conn.cursor()
    cursor.execute('''
        INSERT OR REPLACE INTO documents (filename, path, size, modified, ingested_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        metadata['filename'],
        doc_path,
        metadata['size'],
        metadata['modified'],
        metadata['ingested_at']
    ))
    conn.commit()
    return cursor.lastrowid


def store_index(document_id: int, index_data: dict) -> None:
    """Store index entries for a document."""
    conn = _get_connection()
    cursor = conn.cursor()
    # Remove old index entries for this document
    cursor.execute('DELETE FROM index_entries WHERE document_id = ?', (document_id,))
    # Insert new index entries
    for term, freq in index_data.items():
        cursor.execute('INSERT INTO index_entries (document_id, term, frequency) VALUES (?, ?, ?)',
                       (document_id, term, freq))
    conn.commit()


def store_query(query_text: str) -> int:
    """Store a user query and return its id."""
    conn = _get_connection()
    cursor = conn.cursor()
    queried_at = datetime.datetime.utcnow()
    cursor.execute('INSERT INTO queries (query_text, queried_at) VALUES (?, ?)', (query_text, queried_at))
    conn.commit()
    return cursor.lastrowid


def fetch_documents() -> list:
    """Fetch all documents metadata."""
    conn = _get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, filename, path, size, modified, ingested_at FROM documents')
    rows = cursor.fetchall()
    docs = []
    for r in rows:
        docs.append({
            'id': r[0],
            'filename': r[1],
            'path': r[2],
            'size': r[3],
            'modified': r[4],
            'ingested_at': r[5]
        })
    return docs


def fetch_index(document_id: int) -> dict:
    """Fetch index entries for a document."""
    conn = _get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT term, frequency FROM index_entries WHERE document_id = ?', (document_id,))
    rows = cursor.fetchall()
    return {term: freq for term, freq in rows}


def fetch_queries() -> list:
    """Fetch all stored queries."""
    conn = _get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, query_text, queried_at FROM queries ORDER BY queried_at DESC')
    rows = cursor.fetchall()
    return [{'id': r[0], 'query_text': r[1], 'queried_at': r[2]} for r in rows]
