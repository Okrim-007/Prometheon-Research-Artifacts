import re
from collections import defaultdict
from typing import Dict, List, Tuple
from src.database import Database

class Indexer:
    def __init__(self, db: Database):
        self.db = db

    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words."""
        text = text.lower()
        words = re.findall(r'\b[a-z0-9]+\b', text)
        return [w for w in words if len(w) > 2]

    def build_index(self, doc_id: int, content: str) -> None:
        """Build and persist word index for document."""
        tokens = self.tokenize(content)
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        for position, word in enumerate(tokens):
            cursor.execute(
                'INSERT INTO document_index (doc_id, word, position) VALUES (?, ?, ?)',
                (doc_id, word, position)
            )
        conn.commit()

    def search_index(self, query_words: List[str]) -> Dict[int, int]:
        """Search index for documents containing query words."""
        if not query_words:
            return {}
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        doc_scores = defaultdict(int)
        
        for word in query_words:
            cursor.execute(
                'SELECT DISTINCT doc_id FROM document_index WHERE word = ?',
                (word.lower(),)
            )
            for row in cursor.fetchall():
                doc_scores[row[0]] += 1
        
        return dict(doc_scores)
