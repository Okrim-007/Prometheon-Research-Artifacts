import re
from collections import Counter
from typing import List, Dict
import sqlite3
from src.database import Database

class Indexer:
    def __init__(self, db: Database):
        self.db = db
    
    def tokenize(self, text: str) -> List[str]:
        text = text.lower()
        tokens = re.findall(r'\b[a-z]+\b', text)
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'is', 'are', 'was', 'were'}
        return [t for t in tokens if t not in stop_words and len(t) > 2]
    
    def build_index(self, document_id: int, text: str) -> Dict[str, int]:
        tokens = self.tokenize(text)
        word_freq = Counter(tokens)
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        for word, freq in word_freq.items():
            cursor.execute('''
                INSERT OR REPLACE INTO document_index (document_id, word, frequency)
                VALUES (?, ?, ?)
            ''', (document_id, word, freq))
        
        conn.commit()
        conn.close()
        
        return dict(word_freq)
    
    def search_index(self, query_words: List[str]) -> List[int]:
        if not query_words:
            return []
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        placeholders = ','.join('?' * len(query_words))
        cursor.execute(f'''
            SELECT DISTINCT document_id FROM document_index
            WHERE word IN ({placeholders})
            ORDER BY frequency DESC
        ''', query_words)
        
        results = [row[0] for row in cursor.fetchall()]
        conn.close()
        
        return results
