import hashlib
import math
from typing import List

def generate_embedding(text: str, dimensions: int = 128) -> List[float]:
    """Generate deterministic embedding using hash-based approach."""
    text_bytes = text.encode('utf-8')
    embedding = []
    
    for i in range(dimensions):
        hash_input = f"{text}:{i}".encode('utf-8')
        hash_obj = hashlib.sha256(hash_input)
        hash_int = int(hash_obj.hexdigest(), 16)
        value = ((hash_int % 1000) / 1000.0) * 2.0 - 1.0
        embedding.append(value)
    
    norm = math.sqrt(sum(x**2 for x in embedding))
    if norm > 0:
        embedding = [x / norm for x in embedding]
    
    return embedding

def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    """Calculate cosine similarity between two vectors."""
    if len(vec1) != len(vec2):
        return 0.0
    
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(x**2 for x in vec1))
    norm2 = math.sqrt(sum(x**2 for x in vec2))
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return dot_product / (norm1 * norm2)
