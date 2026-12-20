import sqlite3
import re
from collections import Counter
from src.database import get_db_connection
from src.ingestion import Document

class Index:
    def __init__(self, id, document_id, term, frequency):
        self.id = id
        self.document_id = document_id
        self.term = term
        self.frequency = frequency


def create_index():
    """Create searchable indexes from document content and store them in the DocumentIndex entity."""
    conn = get_db_connection()
    c = conn.cursor()

    # Clear existing indexes
    c.execute('DELETE FROM DocumentIndex')

    c.execute('SELECT id, content FROM Document')
    documents = c.fetchall()

    for doc in documents:
        doc_id = doc['id']
        content = doc['content'].lower()

        # Simple tokenization: words only
        tokens = re.findall(r'\b\w+\b', content)
        frequencies = Counter(tokens)

        for term, freq in frequencies.items():
            c.execute('''
                INSERT INTO DocumentIndex (document_id, term, frequency) VALUES (?, ?, ?)
            ''', (doc_id, term, freq))

    conn.commit()
    conn.close()
