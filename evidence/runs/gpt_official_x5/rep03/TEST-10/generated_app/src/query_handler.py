from typing import List
from embedding_generator import generate_embedding
from embedding_store import search_nearest_embeddings
from file_indexer import read_text_file

def handle_query(db_path: str, query: str) -> List[str]:
    query_emb = generate_embedding(query)
    nearest = search_nearest_embeddings(db_path, query_emb, top_k=5)
    # nearest is list of (file_path, distance)
    results = []
    for file_path, dist in nearest:
        content = read_text_file(file_path)
        results.append(f'File: {file_path}\nDistance: {dist:.4f}\nContent:\n{content}\n')
    return results
