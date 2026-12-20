import sqlite3
from src.indexing import build_index
from src.persistence import get_index, save_query, get_documents

def process_query(query: str) -> str:
    # Simple keyword search in index
    query_words = set(query.lower().split())
    index = get_index()
    doc_scores = {}
    for doc_id, keyword, value in index:
        if keyword == 'word' and value in query_words:
            doc_scores[doc_id] = doc_scores.get(doc_id, 0) + 1
    if not doc_scores:
        result = 'No documents found matching the query.'
    else:
        # Sort docs by score descending
        sorted_docs = sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
        documents = get_documents()
        result_lines = []
        for doc_id, score in sorted_docs:
            snippet = documents[doc_id][:200].replace('\n', ' ') + ('...' if len(documents[doc_id]) > 200 else '')
            result_lines.append(f'Document: {doc_id} (score: {score})\n{snippet}\n')
        result = '\n'.join(result_lines)
    save_query(query, result)
    return result
