from typing import List, NamedTuple
from embedding_generator import generate_embedding_for_query
from index_storage import search_embeddings

class SearchResult(NamedTuple):
    file_path: str
    content: str
    distance: float

def process_query(db_path: str, query: str, top_k: int = 5) -> List[SearchResult]:
    query_emb = generate_embedding_for_query(query)
    raw_results = search_embeddings(db_path, query_emb, top_k)
    return [SearchResult(file_path=fp, content=ct, distance=dist) for fp, ct, dist in raw_results]
