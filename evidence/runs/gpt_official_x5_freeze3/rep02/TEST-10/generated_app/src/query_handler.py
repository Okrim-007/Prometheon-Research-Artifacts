from typing import List, Tuple
from embedding_generator import generate_embedding
from sqlite_index import search_embeddings


def run_query_flow(db_path: str, query: str, top_k: int = 5) -> List[Tuple[str, int, str, float]]:
    """Generate embedding for query, search index, and return relevant text chunks with similarity scores."""
    query_embedding = generate_embedding(query)
    results = search_embeddings(db_path, query_embedding, top_k=top_k)
    return results
