import sqlite3
import datetime
from src.models import Query
from src.persistence import DatabaseManager

# Simple deterministic query processing: find documents with matching words

def process_query(query_text: str) -> Query:
    db = DatabaseManager()
    c = db.conn.cursor()
    # Tokenize query words
    query_words = set(query_text.lower().split())

    # Fetch all documents
    c.execute("SELECT id, title, content FROM documents")
    docs = c.fetchall()

    # Find documents containing any query word
    matched_docs = []
    for doc_id, title, content in docs:
        content_words = set(content.lower().split())
        if query_words & content_words:
            matched_docs.append(f"{title}")

    if matched_docs:
        response_text = f"Matched documents: {', '.join(matched_docs)}"
    else:
        response_text = "No matching documents found."

    created_at = datetime.datetime.utcnow()
    query_id = db.insert_query(query_text=query_text, response_text=response_text, created_at=created_at)
    db.close()

    return Query(id=query_id, query_text=query_text, response_text=response_text, created_at=created_at)
