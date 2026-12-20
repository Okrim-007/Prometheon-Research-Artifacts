import sqlite3
import json
from pathlib import Path

DB_PATH = Path.home() / '.prometheon' / 'index.db'

class Database:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = None
        self.init_db()
    
    def init_db(self):
        self.conn = sqlite3.connect(str(self.db_path))
        cursor = self.conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_path TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                indexed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                chunk_text TEXT NOT NULL,
                chunk_index INTEGER NOT NULL,
                embedding TEXT NOT NULL,
                FOREIGN KEY (document_id) REFERENCES documents(id) ON DELETE CASCADE
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS queries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                query_text TEXT NOT NULL,
                embedding TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.conn.commit()
    
    def add_document(self, file_path, content):
        cursor = self.conn.cursor()
        try:
            cursor.execute(
                'INSERT INTO documents (file_path, content) VALUES (?, ?)',
                (str(file_path), content)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            cursor.execute('SELECT id FROM documents WHERE file_path = ?', (str(file_path),))
            return cursor.fetchone()[0]
    
    def add_chunk(self, document_id, chunk_text, chunk_index, embedding):
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO chunks (document_id, chunk_text, chunk_index, embedding) VALUES (?, ?, ?, ?)',
            (document_id, chunk_text, chunk_index, json.dumps(embedding))
        )
        self.conn.commit()
    
    def get_all_chunks(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, chunk_text, embedding FROM chunks')
        rows = cursor.fetchall()
        return [(row[0], row[1], json.loads(row[2])) for row in rows]
    
    def get_chunk_by_id(self, chunk_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT chunk_text FROM chunks WHERE id = ?', (chunk_id,))
        row = cursor.fetchone()
        return row[0] if row else None
    
    def close(self):
        if self.conn:
            self.conn.close()

def get_db():
    return Database()
