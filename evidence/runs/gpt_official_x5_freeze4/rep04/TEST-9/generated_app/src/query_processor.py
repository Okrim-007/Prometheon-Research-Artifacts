import struct
import math
from typing import List, Tuple, Optional
from src.indexer import Indexer
from src.persistence import PersistenceLayer

class QueryProcessor:
    def __init__(self, persistence: PersistenceLayer, indexer: Indexer):
        self.persistence = persistence
        self.indexer = indexer

    def _vectorize(self, text: str) -> List[float]:
        # Same vectorization as Indexer _vectorize but returns list of floats
        import hashlib
        hash_bytes = hashlib.sha256(text.encode('utf-8')).digest()
        repeated = (hash_bytes * ((128 * 4) // len(hash_bytes) + 1))[:128*4]
        vector = [float(b) for b in repeated]
        return vector

    def _bytes_to_vector(self, b: bytes) -> List[float]:
        return list(struct.unpack('128f', b))

    def _cosine_similarity(self, v1: List[float], v2: List[float]) -> float:
        dot = sum(a*b for a,b in zip(v1,v2))
        norm1 = math.sqrt(sum(a*a for a in v1))
        norm2 = math.sqrt(sum(b*b for b in v2))
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return dot / (norm1 * norm2)

    def process_query(self, query: str, top_k: int = 3) -> List[Tuple[str, float]]:
        self.persistence.log_query(query)
        query_vec = self._vectorize(query)
        candidates = []
        for doc_id, vector_bytes in self.persistence.get_all_indexes():
            doc_vec = self._bytes_to_vector(vector_bytes)
            score = self._cosine_similarity(query_vec, doc_vec)
            candidates.append((doc_id, score))
        candidates.sort(key=lambda x: x[1], reverse=True)
        results = []
        for doc_id, score in candidates[:top_k]:
            doc = self.persistence.get_document_by_id(doc_id)
            if doc:
                _, path, content, _ = doc
                snippet = content[:200].replace('\n', ' ') + ('...' if len(content) > 200 else '')
                results.append((snippet, score))
        return results
