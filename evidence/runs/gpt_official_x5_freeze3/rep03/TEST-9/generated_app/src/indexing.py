import sqlite3
import hashlib
from typing import List
from models import Index, Document

# Simple vector generation: hash content and convert to vector of floats

def generate_content_vector(content: str) -> List[float]:
    # Use SHA256 hash, then convert each byte to float normalized 0-1
    h = hashlib.sha256(content.encode('utf-8')).digest()
    vector = [b / 255.0 for b in h]
    return vector


def store_index_entry(conn: sqlite3.Connection, index: Index) -> None:
    vector_blob = sqlite3.Binary(bytes(int(v * 255) for v in index.vector))
    conn.execute(
        'INSERT INTO indexes (id, document_id, vector) VALUES (?, ?, ?)',
        (index.id, index.document_id, vector_blob)
    )
    conn.commit()


class IndexManager:
    def __init__(self, db_path: str):
        self.conn = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self):
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS indexes (
                id INTEGER PRIMARY KEY,
                document_id INTEGER NOT NULL,
                vector BLOB NOT NULL
            )
        ''')
        self.conn.commit()

    def add_index(self, index: Index) -> None:
        store_index_entry(self.conn, index)

    def get_all_indexes(self) -> List[Index]:
        cursor = self.conn.execute('SELECT id, document_id, vector FROM indexes')
        indexes = []
        for row in cursor:
            id_, document_id, vector_blob = row
            vector = [b / 255.0 for b in vector_blob]
            indexes.append(Index(id=id_, document_id=document_id, vector=vector))
        return indexes
