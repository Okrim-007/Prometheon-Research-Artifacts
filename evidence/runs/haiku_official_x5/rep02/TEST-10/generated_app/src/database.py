import sqlite3
import json
from typing import List, Tuple
from src.config import DB_PATH

class Database:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self.conn = None
        self.init_schema()
    
    def connect(self):
        """Establish database connection."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
    
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()
    
    def init_schema(self):
        """Initialize database schema."""
        self.connect()
        cursor = self.conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id TEXT PRIMARY KEY,
                path TEXT NOT NULL,
                content TEXT NOT NULL,
                chunk_index INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS embeddings (
                id TEXT PRIMARY KEY,
                document_id TEXT NOT NULL,
                vector TEXT NOT NULL,
                chunk_text TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (document_id) REFERENCES documents(id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS indexes (
                name TEXT PRIMARY KEY,
                document_count INTEGER DEFAULT 0,
                chunk_count INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS queries (
                id TEXT PRIMARY KEY,
                query_text TEXT NOT NULL,
                results TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.conn.commit()
        self.close()
    
    def store_document(self, doc_id: str, path: str, content: str, chunk_index: int):
        """Store document chunk in database."""
        self.connect()
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO documents (id, path, content, chunk_index)
            VALUES (?, ?, ?, ?)
        ''', (doc_id, path, content, chunk_index))
        self.conn.commit()
        self.close()
    
    def store_embedding(self, emb_id: str, doc_id: str, vector: List[float], chunk_text: str):
        """Store embedding vector in database."""
        self.connect()
        cursor = self.conn.cursor()
        vector_json = json.dumps(vector)
        cursor.execute('''
            INSERT OR REPLACE INTO embeddings (id, document_id, vector, chunk_text)
            VALUES (?, ?, ?, ?)
        ''', (emb_id, doc_id, vector_json, chunk_text))
        self.conn.commit()
        self.close()
    
    def get_embeddings_by_similarity(self, query_vector: List[float], top_k: int = 5) -> List[Tuple]:
        """Retrieve embeddings sorted by similarity to query vector."""
        self.connect()
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, document_id, vector, chunk_text FROM embeddings')
        rows = cursor.fetchall()
        self.close()
        
        results = []
        for row in rows:
            stored_vector = json.loads(row[2])
            from src.embedder import cosine_similarity
            similarity = cosine_similarity(query_vector, stored_vector)
            results.append((row[0], row[1], row[3], similarity))
        
        results.sort(key=lambda x: x[3], reverse=True)
        return results[:top_k]
    
    def update_index_metadata(self, index_name: str, doc_count: int, chunk_count: int):
        """Update index metadata."""
        self.connect()
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO indexes (name, document_count, chunk_count)
            VALUES (?, ?, ?)
        ''', (index_name, doc_count, chunk_count))
        self.conn.commit()
        self.close()
    
    def store_query_result(self, query_id: str, query_text: str, results: List[dict]):
        """Store query and results."""
        self.connect()
        cursor = self.conn.cursor()
        results_json = json.dumps(results)
        cursor.execute('''
            INSERT INTO queries (id, query_text, results)
            VALUES (?, ?, ?)
        ''', (query_id, query_text, results_json))
        self.conn.commit()
        self.close()
