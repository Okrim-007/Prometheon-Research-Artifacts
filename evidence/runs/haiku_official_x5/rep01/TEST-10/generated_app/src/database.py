import sqlite3
import json
from typing import List, Tuple, Optional
from src.config import DB_PATH

class Database:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self.init_schema()
    
    def init_schema(self):
        """Initialize database schema."""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id TEXT PRIMARY KEY,
                path TEXT NOT NULL,
                content TEXT NOT NULL,
                chunk_index INTEGER NOT NULL
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS embeddings (
                id TEXT PRIMARY KEY,
                document_id TEXT NOT NULL,
                vector TEXT NOT NULL,
                chunk_text TEXT NOT NULL,
                FOREIGN KEY (document_id) REFERENCES documents(id)
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS indexes (
                name TEXT PRIMARY KEY,
                document_count INTEGER DEFAULT 0,
                chunk_count INTEGER DEFAULT 0
            )
        ''')
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS queries (
                id TEXT PRIMARY KEY,
                query_text TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.conn.commit()
    
    def store_document(self, doc_id: str, path: str, content: str, chunk_index: int):
        """Store document chunk in database."""
        self.cursor.execute('''
            INSERT OR REPLACE INTO documents (id, path, content, chunk_index)
            VALUES (?, ?, ?, ?)
        ''', (doc_id, path, content, chunk_index))
        self.conn.commit()
    
    def store_embedding(self, emb_id: str, doc_id: str, vector: List[float], chunk_text: str):
        """Store embedding vector in database."""
        vector_json = json.dumps(vector)
        self.cursor.execute('''
            INSERT OR REPLACE INTO embeddings (id, document_id, vector, chunk_text)
            VALUES (?, ?, ?, ?)
        ''', (emb_id, doc_id, vector_json, chunk_text))
        self.conn.commit()
    
    def get_embeddings_by_similarity(self, query_vector: List[float], top_k: int = 5) -> List[Tuple[str, float, str]]:
        """Retrieve embeddings ranked by similarity to query vector."""
        self.cursor.execute('SELECT id, vector, chunk_text FROM embeddings')
        results = []
        
        for emb_id, vector_json, chunk_text in self.cursor.fetchall():
            vector = json.loads(vector_json)
            from src.embedder import cosine_similarity
            similarity = cosine_similarity(query_vector, vector)
            results.append((emb_id, similarity, chunk_text))
        
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]
    
    def update_index_metadata(self, index_name: str, doc_count: int, chunk_count: int):
        """Update index metadata."""
        self.cursor.execute('''
            INSERT OR REPLACE INTO indexes (name, document_count, chunk_count)
            VALUES (?, ?, ?)
        ''', (index_name, doc_count, chunk_count))
        self.conn.commit()
    
    def get_document_count(self) -> int:
        """Get total number of documents."""
        self.cursor.execute('SELECT COUNT(DISTINCT path) FROM documents')
        return self.cursor.fetchone()[0]
    
    def get_chunk_count(self) -> int:
        """Get total number of chunks."""
        self.cursor.execute('SELECT COUNT(*) FROM documents')
        return self.cursor.fetchone()[0]
    
    def close(self):
        """Close database connection."""
        self.conn.close()
