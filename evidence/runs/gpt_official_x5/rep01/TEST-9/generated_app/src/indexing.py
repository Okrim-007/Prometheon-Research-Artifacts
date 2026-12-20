import persistence
import re


def create_index(document_id: int, content: str) -> dict:
    """Create an index (term frequency) for the given document content."""
    words = re.findall(r'\b\w+\b', content.lower())
    index = {}
    for w in words:
        index[w] = index.get(w, 0) + 1
    persistence.store_index(document_id, index)
    return index


def update_index(document_id: int, content: str) -> dict:
    """Update the index for a document by recreating it."""
    return create_index(document_id, content)


def query_index(term: str) -> list:
    """Return list of document ids where the term appears."""
    conn = persistence._get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT document_id FROM index_entries WHERE term = ?', (term.lower(),))
    rows = cursor.fetchall()
    return [r[0] for r in rows]
