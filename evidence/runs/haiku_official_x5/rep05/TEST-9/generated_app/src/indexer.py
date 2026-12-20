import re
from collections import Counter
from typing import Dict, List
from src.database import Database

class Indexer:
    def __init__(self, db: Database):
        self.db = db

    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words."""
        text = text.lower()
        words = re.findall(r'\b[a-z]+\b', text)
        return [w for w in words if len(w) > 2]

    def build_index(self, document_id: int, content: str) -> Dict[str, int]:
        """Build word frequency index for document."""
        tokens = self.tokenize(content)
        word_freq = Counter(tokens)
        return dict(word_freq)

    def persist_index(self, document_id: int, word_freq: Dict[str, int]) -> None:
        """Persist word index to database."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        for word, frequency in word_freq.items():
            cursor.execute('''
                INSERT INTO document_index (document_id, word, frequency)
                VALUES (?, ?, ?)
            ''', (document_id, word, frequency))
        
        conn.commit()
