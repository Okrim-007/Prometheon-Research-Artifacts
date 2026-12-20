import re
from typing import List, Tuple
from src.database import Database

class Indexer:
    def __init__(self, db: Database):
        self.db = db

    def tokenize_text(self, text: str) -> List[str]:
        """Tokenize text into words."""
        text = text.lower()
        words = re.findall(r'\b\w+\b', text)
        return [w for w in words if len(w) > 2]

    def generate_index(self, document_id: int, content: str) -> None:
        """Generate and store word index for document."""
        tokens = self.tokenize_text(content)
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM document_index WHERE document_id = ?', (document_id,))
        
        for position, word in enumerate(tokens):
            cursor.execute('''
                INSERT INTO document_index (document_id, word, position)
                VALUES (?, ?, ?)
            ''', (document_id, word, position))
        
        conn.commit()
