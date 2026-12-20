import sqlite3
from typing import Optional

class Indexer:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self._conn: Optional[sqlite3.Connection] = None
        self._connect()
        self._initialize_schema()

    def _connect(self) -> None:
        self._conn = sqlite3.connect(self.db_path)
        self._conn.execute('PRAGMA foreign_keys = ON')

    def _initialize_schema(self) -> None:
        cur = self._conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY,
                path TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                last_modified INTEGER NOT NULL
            )
        ''')
        cur.execute('''
            CREATE VIRTUAL TABLE IF NOT EXISTS documents_fts USING fts5(
                content,
                content='documents',
                content_rowid='id'
            )
        ''')
        self._conn.commit()

    def add_or_update_document(self, doc_id: int, path: str, content: str, last_modified: int) -> None:
        cur = self._conn.cursor()
        cur.execute('SELECT last_modified FROM documents WHERE id = ?', (doc_id,))
        row = cur.fetchone()
        if row is None:
            cur.execute(
                'INSERT INTO documents (id, path, content, last_modified) VALUES (?, ?, ?, ?)',
                (doc_id, path, content, last_modified)
            )
            cur.execute('INSERT INTO documents_fts(rowid, content) VALUES (?, ?)', (doc_id, content))
        else:
            if row[0] < last_modified:
                cur.execute(
                    'UPDATE documents SET content = ?, last_modified = ? WHERE id = ?',
                    (content, last_modified, doc_id)
                )
                cur.execute('UPDATE documents_fts SET content = ? WHERE rowid = ?', (content, doc_id))
        self._conn.commit()

    def search(self, query: str, limit: int = 10) -> list[int]:
        cur = self._conn.cursor()
        cur.execute(
            'SELECT rowid FROM documents_fts WHERE documents_fts MATCH ? LIMIT ?',
            (query, limit)
        )
        return [row[0] for row in cur.fetchall()]

    def get_document_content(self, doc_id: int) -> str:
        cur = self._conn.cursor()
        cur.execute('SELECT content FROM documents WHERE id = ?', (doc_id,))
        row = cur.fetchone()
        return row[0] if row else ''

    def close(self) -> None:
        if self._conn:
            self._conn.close()
            self._conn = None
