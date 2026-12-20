from typing import List, Tuple
from embedding_generator import generate_embedding
from persistence import DatabaseManager
import math

class Query:
    def __init__(self, text: str):
        self.text = text
        self.embedding = generate_embedding(text)

def _cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    dot = sum(a*b for a,b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a*a for a in vec1))
    norm2 = math.sqrt(sum(b*b for b in vec2))
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (norm1 * norm2)

class QueryProcessor:
    def __init__(self, db_path: str):
        self.db = DatabaseManager(db_path)

    def process_query(self, query_text: str, top_k: int = 5) -> List[Tuple[str, float]]:
        query = Query(query_text)
        all_embeddings = self.db.get_all_embeddings()
        scored = []
        for file_id, segment_index, embedding, content in all_embeddings:
            score = _cosine_similarity(query.embedding, embedding)
            scored.append((file_id, segment_index, content, score))
        scored.sort(key=lambda x: x[3], reverse=True)
        results = []
        for file_id, segment_index, content, score in scored[:top_k]:
            file_path = self.db.get_file_path(file_id) or ""
            results.append((f"{file_path} [segment {segment_index}]: {content}", score))
        return results

    def close(self):
        self.db.close()

process_query = QueryProcessor
