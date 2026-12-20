import sqlite3
import os
from typing import List, Tuple
from src.document_manager import DOCUMENTS_DIR

INDEX_DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'index.db')


def initialize_index_db() -> None:
    """Create the index database and tables if they do not exist."""
    with sqlite3.connect(INDEX_DB_PATH) as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT UNIQUE NOT NULL
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS index_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                content TEXT NOT NULL,
                FOREIGN KEY(document_id) REFERENCES documents(id) ON DELETE CASCADE
            )
        ''')
        c.execute('''
            CREATE INDEX IF NOT EXISTS idx_content ON index_entries(content)
        ''')
        conn.commit()


def index_document(filename: str, content: str) -> None:
    """Index the given document content in the database."""
    with sqlite3.connect(INDEX_DB_PATH) as conn:
        c = conn.cursor()
        # Insert or ignore document
        c.execute('INSERT OR IGNORE INTO documents (filename) VALUES (?)', (filename,))
        c.execute('SELECT id FROM documents WHERE filename = ?', (filename,))
        doc_id = c.fetchone()[0]

        # Remove old index entries for this document
        c.execute('DELETE FROM index_entries WHERE document_id = ?', (doc_id,))

        # For simplicity, index the whole content as one entry
        c.execute('INSERT INTO index_entries (document_id, content) VALUES (?, ?)', (doc_id, content))
        conn.commit()


def query_index(query: str) -> List[Tuple[str, str]]:
    """Query the index for documents matching the query string.

    Returns a list of tuples (filename, matched_content).
    """
    with sqlite3.connect(INDEX_DB_PATH) as conn:
        c = conn.cursor()
        # Simple LIKE search for demonstration
        like_query = f'%{query}%'
        c.execute('''
            SELECT d.filename, i.content
            FROM index_entries i
            JOIN documents d ON i.document_id = d.id
            WHERE i.content LIKE ?
        ''', (like_query,))
        results = c.fetchall()
    return results
