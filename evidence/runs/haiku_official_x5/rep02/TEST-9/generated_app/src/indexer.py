import re
from collections import Counter
import json
from src.database import Database

class Indexer:
    def __init__(self, db: Database):
        self.db = db
    
    def tokenize(self, text: str) -> list:
        text = text.lower()
        words = re.findall(r'\b[a-z]+\b', text)
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'is', 'was', 'are', 'be', 'been', 'being'}
        return [w for w in words if w not in stop_words and len(w) > 2]
    
    def build_index(self, document_id: int, content: str) -> dict:
        tokens = self.tokenize(content)
        word_freq = dict(Counter(tokens))
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM document_index WHERE document_id = ?', (document_id,))
        cursor.execute(
            'INSERT INTO document_index (document_id, word_freq) VALUES (?, ?)',
            (document_id, json.dumps(word_freq))
        )
        conn.commit()
        conn.close()
        
        return word_freq
    
    def search_index(self, document_id: int) -> dict:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT word_freq FROM document_index WHERE document_id = ?', (document_id,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return json.loads(result[0])
        return {}
