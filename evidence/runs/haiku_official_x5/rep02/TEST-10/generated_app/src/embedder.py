import hashlib
import math
from typing import List

def generate_embedding(text: str, dimensions: int = 128) -> List[float]:
    """Generate deterministic embedding using hash-based approach."""
    hash_obj = hashlib.sha256(text.encode())
    hash_bytes = hash_obj.digest()
    
    embedding = []
    for i in range(dimensions):
        byte_idx = i % len(hash_bytes)
        bit_idx = (i // len(hash_bytes)) % 8
        byte_val = hash_bytes[byte_idx]
        bit_val = (byte_val >> bit_idx) & 1
        embedding.append(float(bit_val) * 2.0 - 1.0)
    
    norm = math.sqrt(sum(x * x for x in embedding))
    if norm > 0:
        embedding = [x / norm for x in embedding]
    
    return embedding

def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    """Calculate cosine similarity between two vectors."""
    if len(vec1) != len(vec2):
        return 0.0
    
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(x * x for x in vec1))
    norm2 = math.sqrt(sum(x * x for x in vec2))
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return dot_product / (norm1 * norm2)
