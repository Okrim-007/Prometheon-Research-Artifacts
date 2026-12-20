from typing import List, NamedTuple
from embedding_generator import generate_embedding_vector
from sqlite_index import search_embeddings

class SearchResult(NamedTuple):
    path: str
    similarity: float

def process_query(db_path: str, query_text: str, top_k: int = 5) -> List[SearchResult]:
    """Process a user query by generating its embedding and searching the index."""
    query_embedding = generate_embedding_vector(query_text)
    raw_results = search_embeddings(db_path, query_embedding, top_k=top_k)
    return [SearchResult(path=path, similarity=sim) for path, sim in raw_results]
