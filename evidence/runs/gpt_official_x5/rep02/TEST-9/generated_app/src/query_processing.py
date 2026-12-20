import sqlite3
from typing import List, Tuple
from src.document_ingestion import ingest_documents
from src.indexing import create_index, store_index

INDEX_DB = 'index.db'


def retrieve_relevant_documents(query: str) -> List[Tuple[str, int]]:
    """Retrieve documents relevant to the query.

    Returns a list of tuples (doc_id, score) sorted by score descending.
    Score is the count of query words found in the document.
    """
    conn = sqlite3.connect(INDEX_DB)
    c = conn.cursor()

    query_words = query.lower().split()
    doc_scores = {}

    for word in query_words:
        c.execute('SELECT doc_id FROM index_entries WHERE word = ?', (word,))
        rows = c.fetchall()
        for (doc_id,) in rows:
            doc_scores[doc_id] = doc_scores.get(doc_id, 0) + 1

    conn.close()

    # Sort documents by score descending
    sorted_docs = sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
    return sorted_docs


def process_query(query: str) -> str:
    """Process the user query and generate an answer string."""
    relevant_docs = retrieve_relevant_documents(query)
    if not relevant_docs:
        return "No relevant documents found."

    # For simplicity, generate answer by listing doc_ids with scores
    answer_lines = ["Relevant documents for query '{}':".format(query)]
    for doc_id, score in relevant_docs:
        answer_lines.append(f"- Document ID: {doc_id}, Score: {score}")
    return '\n'.join(answer_lines)


def generate_answer(query: str) -> str:
    """Wrapper to process query and generate answer."""
    return process_query(query)
