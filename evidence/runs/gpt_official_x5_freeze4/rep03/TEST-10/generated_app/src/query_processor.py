from typing import List, NamedTuple
from embedding_generator import generate_embedding_for_query
from index_storage import search_embeddings

class SearchResult(NamedTuple):
    reference: str
    similarity: float

def process_query(db_path: str, query: str, top_k: int = 5) -> List[SearchResult]:
    query_embedding = generate_embedding_for_query(query)
    raw_results = search_embeddings(db_path, query_embedding, top_k)
    return [SearchResult(reference=ref, similarity=sim) for ref, sim in raw_results]
