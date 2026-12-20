import sqlite3
from src.database import get_db_connection
from src.indexing import Index

class Query:
    def __init__(self, id, query_text, result, created_at):
        self.id = id
        self.query_text = query_text
        self.result = result
        self.created_at = created_at


def process_query(query_text):
    """Process user queries by searching indexes, generating answers, and storing query results."""
    conn = get_db_connection()
    c = conn.cursor()

    # Normalize query
    query_terms = query_text.lower().split()

    # Find documents matching any of the query terms
    placeholders = ','.join('?' for _ in query_terms)
    c.execute(f'''
        SELECT Document.id, Document.path, SUM(DocumentIndex.frequency) as score
        FROM DocumentIndex
        JOIN Document ON DocumentIndex.document_id = Document.id
        WHERE DocumentIndex.term IN ({placeholders})
        GROUP BY Document.id
        ORDER BY score DESC
        LIMIT 5
    ''', query_terms)

    results = c.fetchall()

    if not results:
        answer = 'No documents found matching the query.'
    else:
        answer_lines = []
        for row in results:
            answer_lines.append(f"{row['path']} (score: {row['score']})")
        answer = '\n'.join(answer_lines)

    created_at = __import__('datetime').datetime.utcnow().isoformat() + 'Z'

    c.execute('''
        INSERT INTO Query (query_text, result, created_at) VALUES (?, ?, ?)
    ''', (query_text, answer, created_at))

    conn.commit()
    conn.close()

    return answer
