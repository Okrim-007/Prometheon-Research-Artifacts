import sqlite3
import json
from datetime import datetime
from src.models import Index
from src.persistence import Database

class Indexer:
    def __init__(self, db: Database):
        self.db = db

    def create_or_update_index(self, document_id: int, content: str):
        terms = self._tokenize(content)
        term_freq = {}
        for term in terms:
            term_freq[term] = term_freq.get(term, 0) + 1

        now = datetime.utcnow()

        with self.db.cursor() as c:
            # Delete old index entries for this document
            c.execute('DELETE FROM indexes WHERE document_id = ?', (document_id,))
            # Insert new index entries
            for term, freq in term_freq.items():
                c.execute('''
                    INSERT INTO indexes (document_id, term, frequency, last_updated)
                    VALUES (?, ?, ?, ?)
                ''', (document_id, term, freq, now))

    def _tokenize(self, text: str) -> list[str]:
        # Simple tokenizer: lowercase, split on non-alphanumeric
        import re
        tokens = re.findall(r'\b\w+\b', text.lower())
        return tokens

    def get_index_for_term(self, term: str):
        with self.db.cursor() as c:
            c.execute('SELECT * FROM indexes WHERE term = ?', (term.lower(),))
            rows = c.fetchall()
            return [Index(id=row['id'], document_id=row['document_id'], term=row['term'], frequency=row['frequency'], last_updated=row['last_updated']) for row in rows]
