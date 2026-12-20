import sqlite3
from typing import Optional, List, Tuple

class DatabaseManager:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.conn.execute('PRAGMA foreign_keys = ON')
        self._initialize_schema()

    def _initialize_schema(self):
        c = self.conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS text_files (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                path TEXT UNIQUE NOT NULL
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS embeddings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_id INTEGER NOT NULL,
                segment_index INTEGER NOT NULL,
                embedding BLOB NOT NULL,
                content TEXT NOT NULL,
                FOREIGN KEY(file_id) REFERENCES text_files(id) ON DELETE CASCADE,
                UNIQUE(file_id, segment_index)
            )
        ''')
        self.conn.commit()

    def add_text_file(self, path: str) -> int:
        c = self.conn.cursor()
        c.execute('INSERT OR IGNORE INTO text_files (path) VALUES (?)', (path,))
        self.conn.commit()
        c.execute('SELECT id FROM text_files WHERE path = ?', (path,))
        row = c.fetchone()
        return row[0] if row else -1

    def add_embedding(self, file_id: int, segment_index: int, embedding: List[float], content: str) -> None:
        c = self.conn.cursor()
        # Store embedding as bytes (float32 array)
        import struct
        embedding_bytes = struct.pack(f'{len(embedding)}f', *embedding)
        c.execute('''
            INSERT OR REPLACE INTO embeddings (file_id, segment_index, embedding, content)
            VALUES (?, ?, ?, ?)
        ''', (file_id, segment_index, embedding_bytes, content))
        self.conn.commit()

    def get_all_embeddings(self) -> List[Tuple[int, int, List[float], str]]:
        c = self.conn.cursor()
        c.execute('SELECT file_id, segment_index, embedding, content FROM embeddings')
        rows = c.fetchall()
        import struct
        results = []
        for file_id, segment_index, embedding_bytes, content in rows:
            length = len(embedding_bytes) // 4
            embedding = list(struct.unpack(f'{length}f', embedding_bytes))
            results.append((file_id, segment_index, embedding, content))
        return results

    def get_file_path(self, file_id: int) -> Optional[str]:
        c = self.conn.cursor()
        c.execute('SELECT path FROM text_files WHERE id = ?', (file_id,))
        row = c.fetchone()
        return row[0] if row else None

    def close(self):
        self.conn.close()
