import os
import sqlite3
from typing import Optional

class DatabaseManager:
    def __init__(self, db_path: str = "data/indexes.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(self.db_path, detect_types=sqlite3.PARSE_DECLTYPES)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self._initialize_schema()

    def _initialize_schema(self):
        c = self.conn.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP NOT NULL
        )""")
        c.execute("""
        CREATE TABLE IF NOT EXISTS indexes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_id INTEGER NOT NULL,
            vector BLOB NOT NULL,
            created_at TIMESTAMP NOT NULL,
            FOREIGN KEY(document_id) REFERENCES documents(id) ON DELETE CASCADE
        )""")
        c.execute("""
        CREATE TABLE IF NOT EXISTS queries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query_text TEXT NOT NULL,
            response_text TEXT NOT NULL,
            created_at TIMESTAMP NOT NULL
        )""")
        self.conn.commit()

    def insert_document(self, title: str, content: str, created_at) -> int:
        c = self.conn.cursor()
        c.execute(
            "INSERT INTO documents (title, content, created_at) VALUES (?, ?, ?)"
            , (title, content, created_at)
        )
        self.conn.commit()
        return c.lastrowid

    def insert_index(self, document_id: int, vector: bytes, created_at) -> int:
        c = self.conn.cursor()
        c.execute(
            "INSERT INTO indexes (document_id, vector, created_at) VALUES (?, ?, ?)"
            , (document_id, vector, created_at)
        )
        self.conn.commit()
        return c.lastrowid

    def insert_query(self, query_text: str, response_text: str, created_at) -> int:
        c = self.conn.cursor()
        c.execute(
            "INSERT INTO queries (query_text, response_text, created_at) VALUES (?, ?, ?)"
            , (query_text, response_text, created_at)
        )
        self.conn.commit()
        return c.lastrowid

    def fetch_all_documents(self):
        c = self.conn.cursor()
        c.execute("SELECT id, title, content, created_at FROM documents")
        return c.fetchall()

    def fetch_indexes(self):
        c = self.conn.cursor()
        c.execute("SELECT id, document_id, vector, created_at FROM indexes")
        return c.fetchall()

    def close(self):
        self.conn.close()
