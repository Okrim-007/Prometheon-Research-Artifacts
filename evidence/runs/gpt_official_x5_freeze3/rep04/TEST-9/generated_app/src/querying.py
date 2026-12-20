from persistence import get_indexes, save_query
from indexing import create_indexes
from text_processing import search_index

def answer_query(query: str) -> str:
    """Accept user queries, search indexes for relevant content, generate answers, and return responses."""
    indexes = get_indexes()
    results = search_index(query, indexes)
    # For simplicity, concatenate matched document snippets
    answer = '\n'.join(results) if results else 'No relevant documents found.'
    save_query(query, answer)
    return answer
