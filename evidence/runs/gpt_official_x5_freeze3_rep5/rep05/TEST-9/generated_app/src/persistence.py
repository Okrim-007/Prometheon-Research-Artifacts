import os
import sqlite3

DOCUMENTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'documents')
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'app.db')

os.makedirs(DOCUMENTS_DIR, exist_ok=True)
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

# Document persistence

def save_document(doc_id: str, content: str) -> None:
    path = os.path.join(DOCUMENTS_DIR, f'{doc_id}.txt')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)


def get_documents() -> dict[str, str]:
    docs = {}
    for filename in os.listdir(DOCUMENTS_DIR):
        if filename.endswith('.txt'):
            doc_id = filename[:-4]
            path = os.path.join(DOCUMENTS_DIR, filename)
            with open(path, 'r', encoding='utf-8') as f:
                docs[doc_id] = f.read()
    return docs

# SQLite helpers

def _get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('PRAGMA foreign_keys = ON')
    return conn

# Index persistence

def save_index(index_entries: list[tuple[str, str, str]]) -> None:
    # index_entries: list of (doc_id, keyword, value)
    with _get_connection() as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS index_entries (doc_id TEXT, keyword TEXT, value TEXT, PRIMARY KEY(doc_id, keyword))')
        conn.execute('DELETE FROM index_entries')
        conn.executemany('INSERT INTO index_entries (doc_id, keyword, value) VALUES (?, ?, ?)', index_entries)
        conn.commit()


def get_index() -> list[tuple[str, str, str]]:
    with _get_connection() as conn:
        cursor = conn.execute('SELECT doc_id, keyword, value FROM index_entries')
        return cursor.fetchall()

# Query persistence

def save_query(query_text: str, result_text: str) -> None:
    with _get_connection() as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS queries (id INTEGER PRIMARY KEY AUTOINCREMENT, query TEXT, result TEXT)')
        conn.execute('INSERT INTO queries (query, result) VALUES (?, ?)', (query_text, result_text))
        conn.commit()


def get_query(query_id: int) -> tuple[int, str, str] | None:
    with _get_connection() as conn:
        cursor = conn.execute('SELECT id, query, result FROM queries WHERE id = ?', (query_id,))
        return cursor.fetchone()
