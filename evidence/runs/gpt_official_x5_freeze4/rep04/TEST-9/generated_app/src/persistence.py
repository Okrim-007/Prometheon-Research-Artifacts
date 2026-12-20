import sqlite3
import threading
from typing import Optional, List, Tuple, Any

class PersistenceLayer:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls, db_path: str = "data.db"):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._initialized = False
        return cls._instance

    def __init__(self, db_path: str = "data.db"):
        if self._initialized:
            return
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self._create_tables()
        self._initialized = True

    def _create_tables(self):
        c = self.conn.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path TEXT UNIQUE NOT NULL,
            content TEXT NOT NULL,
            metadata TEXT
        )
        """)
        c.execute("""
        CREATE TABLE IF NOT EXISTS indexes (
            doc_id INTEGER PRIMARY KEY,
            vector BLOB NOT NULL,
            FOREIGN KEY(doc_id) REFERENCES documents(id) ON DELETE CASCADE
        )
        """)
        c.execute("""
        CREATE TABLE IF NOT EXISTS query_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)
        self.conn.commit()

    def insert_document(self, path: str, content: str, metadata: Optional[str] = None) -> int:
        c = self.conn.cursor()
        c.execute("INSERT OR REPLACE INTO documents (path, content, metadata) VALUES (?, ?, ?)"
                  , (path, content, metadata))
        self.conn.commit()
        return c.lastrowid

    def get_document_by_path(self, path: str) -> Optional[Tuple[int, str, str, Optional[str]]]:
        c = self.conn.cursor()
        c.execute("SELECT id, path, content, metadata FROM documents WHERE path = ?", (path,))
        return c.fetchone()

    def get_document_by_id(self, doc_id: int) -> Optional[Tuple[int, str, str, Optional[str]]]:
        c = self.conn.cursor()
        c.execute("SELECT id, path, content, metadata FROM documents WHERE id = ?", (doc_id,))
        return c.fetchone()

    def insert_index(self, doc_id: int, vector: bytes) -> None:
        c = self.conn.cursor()
        c.execute("INSERT OR REPLACE INTO indexes (doc_id, vector) VALUES (?, ?)"
                  , (doc_id, vector))
        self.conn.commit()

    def get_index(self, doc_id: int) -> Optional[bytes]:
        c = self.conn.cursor()
        c.execute("SELECT vector FROM indexes WHERE doc_id = ?", (doc_id,))
        row = c.fetchone()
        if row:
            return row[0]
        return None

    def get_all_indexes(self) -> List[Tuple[int, bytes]]:
        c = self.conn.cursor()
        c.execute("SELECT doc_id, vector FROM indexes")
        return c.fetchall()

    def log_query(self, query: str) -> None:
        c = self.conn.cursor()
        c.execute("INSERT INTO query_logs (query) VALUES (?)", (query,))
        self.conn.commit()

    def close(self):
        self.conn.close()
