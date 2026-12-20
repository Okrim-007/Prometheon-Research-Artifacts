from typing import List
from embedding_generator import generate_query_embedding
from sqlite_index import search_nearest_embeddings


def run_query_answering_flow(db_path: str, query: str, top_k: int = 5) -> str:
    query_embedding = generate_query_embedding(query)
    nearest = search_nearest_embeddings(db_path, query_embedding, top_k=top_k)
    # Compose answer by concatenating the most similar segments
    if not nearest:
        return "No relevant information found."
    answer_segments = [f"[{i+1}] {seg_text}" for i, (_, _, seg_text, _) in enumerate(nearest)]
    answer = "\n".join(answer_segments)
    return answer
