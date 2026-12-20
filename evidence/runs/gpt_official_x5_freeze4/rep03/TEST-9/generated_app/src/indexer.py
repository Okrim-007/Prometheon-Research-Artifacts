import sqlite3
import re
from src.document_manager import DocumentManager

class Indexer:
    def __init__(self, db, document_manager: DocumentManager):
        self.db = db
        self.document_manager = document_manager

    def _extract_terms(self, text: str) -> set:
        # Simple tokenizer: lowercase, split on non-alphanumeric
        terms = set(re.findall(r'\b\w+\b', text.lower()))
        return terms

    def index_document(self, document_id: int) -> None:
        doc = self.document_manager.get_document(document_id)
        terms = self._extract_terms(doc['content'])
        with self.db.get_connection() as conn:
            c = conn.cursor()
            # Remove old terms for this document
            c.execute("DELETE FROM index_terms WHERE document_id = ?", (document_id,))
            # Insert new terms
            c.executemany(
                "INSERT OR IGNORE INTO index_terms (term, document_id) VALUES (?, ?)",
                ((term, document_id) for term in terms)
            )
