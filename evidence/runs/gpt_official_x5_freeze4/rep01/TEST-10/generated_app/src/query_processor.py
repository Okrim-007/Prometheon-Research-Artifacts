from typing import List
from embedding_generator import generate_embedding
from database import search_embeddings

def process_query(db_path: str, query: str) -> str:
    query_emb = generate_embedding(query)
    results = search_embeddings(db_path, query_emb, top_k=5)
    if not results:
        return "No relevant information found."
    # Simple answer: concatenate top text segments
    answer = '\n---\n'.join(text for text, _ in results)
    return answer
