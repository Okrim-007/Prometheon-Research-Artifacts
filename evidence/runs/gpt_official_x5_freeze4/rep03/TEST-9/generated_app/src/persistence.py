import sqlite3
from contextlib import contextmanager

class Database:
    def __init__(self, db_path: str = "documents.db"):
        self.db_path = db_path
        self._conn = None
        self._initialize()

    def _initialize(self):
        with self.get_connection() as conn:
            c = conn.cursor()
            c.execute("""
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    path TEXT UNIQUE NOT NULL,
                    content TEXT NOT NULL,
                    metadata TEXT
                )
            """)
            c.execute("""
                CREATE TABLE IF NOT EXISTS index_terms (
                    term TEXT NOT NULL,
                    document_id INTEGER NOT NULL,
                    FOREIGN KEY(document_id) REFERENCES documents(id),
                    PRIMARY KEY(term, document_id)
                )
            """)
            c.execute("""
                CREATE TABLE IF NOT EXISTS queries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    query_text TEXT NOT NULL,
                    result TEXT
                )
            """)
            conn.commit()

    @contextmanager
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        try:
            yield conn
        finally:
            conn.commit()
            conn.close()
