from typing import Tuple, Sequence
from src.embedding_generator import generate_embedding
from src.sqlite_index import search_embeddings
from src.answer_generator import generate_answer


def run_query_answering_flow(query: str) -> Tuple[str, Sequence[str]]:
    query_embedding = generate_embedding(query)
    retrieved = list(search_embeddings(query_embedding, top_k=5))
    answer, sources = generate_answer(retrieved, query)
    return answer, sources
