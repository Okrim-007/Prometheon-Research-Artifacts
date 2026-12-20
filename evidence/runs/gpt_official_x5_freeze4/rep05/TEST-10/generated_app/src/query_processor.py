from typing import List, Tuple
from embedding_generator import generate_embedding
from sqlite_index import search_embeddings


def process_query(db_path: str, query: str) -> str:
    """Process the user query by generating embedding, searching the index, and generating an answer with source references."""
    query_embedding = generate_embedding(query)
    results = search_embeddings(db_path, query_embedding, top_k=5)

    if not results:
        return "No relevant documents found."

    # Compose answer with source references
    answer_lines = ["Answer based on the following sources:"]
    for file_path, start, end, chunk_text, dist in results:
        snippet = chunk_text.replace('\n', ' ').strip()
        if len(snippet) > 200:
            snippet = snippet[:197] + '...'
        answer_lines.append(f"- {file_path} [{start}:{end}]: {snippet}")

    return '\n'.join(answer_lines)
