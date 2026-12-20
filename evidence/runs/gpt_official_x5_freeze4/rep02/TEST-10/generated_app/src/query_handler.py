from typing import List, Tuple
from embedding_generator import generate_embedding
from database import search_embeddings


def run_query_answering_flow(db_path: str, query: str, top_k: int = 3) -> List[Tuple[str, str, float]]:
    query_embedding: List[float] = generate_embedding(query)
    results = search_embeddings(db_path, query_embedding, top_k=top_k)
    return results
