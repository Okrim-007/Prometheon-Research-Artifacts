import sqlite3
from src.indexer import Indexer
from src.document_manager import DocumentManager
from src.persistence import Database

class QueryProcessor:
    def __init__(self, db: Database, indexer: Indexer, document_manager: DocumentManager):
        self.db = db
        self.indexer = indexer
        self.document_manager = document_manager

    def _extract_terms(self, query: str) -> set:
        import re
        return set(re.findall(r'\b\w+\b', query.lower()))

    def search(self, query: str) -> list:
        terms = self._extract_terms(query)
        if not terms:
            return []
        with self.db.get_connection() as conn:
            c = conn.cursor()
            # Find documents matching any of the terms
            placeholders = ','.join('?' for _ in terms)
            c.execute(f"""
                SELECT document_id, COUNT(*) as term_count
                FROM index_terms
                WHERE term IN ({placeholders})
                GROUP BY document_id
                ORDER BY term_count DESC
                LIMIT 10
            """, tuple(terms))
            rows = c.fetchall()
            results = []
            for document_id, term_count in rows:
                doc = self.document_manager.get_document(document_id)
                results.append({
                    'document_id': document_id,
                    'path': doc['path'],
                    'metadata': doc['metadata'],
                    'term_count': term_count,
                    'content_snippet': doc['content'][:200].replace('\n', ' ') + ('...' if len(doc['content']) > 200 else '')
                })
            return results

    def save_query_result(self, query: str, result_text: str) -> int:
        with self.db.get_connection() as conn:
            c = conn.cursor()
            c.execute(
                "INSERT INTO queries (query_text, result) VALUES (?, ?)",
                (query, result_text)
            )
            return c.lastrowid
