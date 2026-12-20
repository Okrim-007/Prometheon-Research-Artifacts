from typing import List, Tuple
from embedding_generator import generate_embedding
from sqlite_index import search_embeddings


def process_query(db_path: str, query: str, top_k: int = 5) -> List[Tuple[str, str, float]]:
    """Process the user query by generating its embedding, searching the index, and returning results."""
    query_embedding = generate_embedding(query)
    results = search_embeddings(db_path, query_embedding, top_k=top_k)
    return results
