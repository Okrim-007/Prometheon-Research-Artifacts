from typing import List

# For deterministic embeddings, we use a simple hash-based vector generation
# This is a stub for demonstration; real embeddings would use ML models

def _simple_hash_vector(text: str, dim: int = 128) -> List[float]:
    # Generate a deterministic vector from text
    vector = [0.0] * dim
    for i, ch in enumerate(text):
        idx = i % dim
        vector[idx] += (ord(ch) % 256) / 256.0
    # Normalize vector
    norm = sum(x*x for x in vector) ** 0.5
    if norm > 0:
        vector = [x / norm for x in vector]
    return vector

def generate_embedding_for_text(text: str) -> List[float]:
    return _simple_hash_vector(text)

def generate_embedding_for_query(query: str) -> List[float]:
    return _simple_hash_vector(query)
