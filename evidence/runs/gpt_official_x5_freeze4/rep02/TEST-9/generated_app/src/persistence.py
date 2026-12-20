import sqlite3
from sqlite3 import Connection
from typing import Optional, List, Tuple
from src.models import Document, IndexEntry
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn: Optional[Connection] = None

    def __enter__(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.execute('PRAGMA foreign_keys = ON;')
        self._create_schema()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            self.conn.commit()
            self.conn.close()
            self.conn = None

    def _create_schema(self):
        c = self.conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                path TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS index_entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                token TEXT NOT NULL,
                position INTEGER NOT NULL,
                FOREIGN KEY(document_id) REFERENCES documents(id) ON DELETE CASCADE
            )
        ''')
        self.conn.commit()

    def insert_document(self, doc: Document) -> int:
        c = self.conn.cursor()
        c.execute(
            'INSERT OR IGNORE INTO documents (path, content, created_at) VALUES (?, ?, ?)',
            (doc.path, doc.content, doc.created_at.isoformat())
        )
        self.conn.commit()
        c.execute('SELECT id FROM documents WHERE path = ?', (doc.path,))
        row = c.fetchone()
        return row[0] if row else -1

    def insert_index_entries(self, entries: List[IndexEntry]) -> None:
        c = self.conn.cursor()
        c.executemany(
            'INSERT INTO index_entries (document_id, token, position) VALUES (?, ?, ?)',
            [(e.document_id, e.token, e.position) for e in entries]
        )
        self.conn.commit()

    def get_document_by_id(self, doc_id: int) -> Optional[Document]:
        c = self.conn.cursor()
        c.execute('SELECT id, path, content, created_at FROM documents WHERE id = ?', (doc_id,))
        row = c.fetchone()
        if row:
            return Document(id=row[0], path=row[1], content=row[2], created_at=datetime.fromisoformat(row[3]))
        return None

    def search_index(self, token: str) -> List[Tuple[int, int]]:
        # Returns list of (document_id, position) tuples
        c = self.conn.cursor()
        c.execute('SELECT document_id, position FROM index_entries WHERE token = ?', (token,))
        return c.fetchall()
