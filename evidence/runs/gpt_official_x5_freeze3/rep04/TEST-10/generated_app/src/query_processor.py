from typing import List, Tuple
from embedding_generator import generate_embedding
from embedding_store import search_embeddings


def process_query(db_path: str, query: str, top_k: int = 5) -> List[Tuple[str, int, str, float]]:
    """Process a user query: generate embedding, search store, return relevant chunks with scores."""
    query_embedding = generate_embedding(query)
    results = search_embeddings(db_path, query_embedding, top_k=top_k)
    return results
