from typing import List
import math

# Simple deterministic embedding generator using character-level hashing and vectorization

def generate_embedding(text: str) -> List[float]:
    """Generate a fixed-size embedding vector from input text."""
    vector_size = 128
    vector = [0.0] * vector_size
    for i, ch in enumerate(text):
        idx = i % vector_size
        vector[idx] += (ord(ch) % 256) / 256.0
    # Normalize vector
    norm = math.sqrt(sum(x * x for x in vector))
    if norm > 0:
        vector = [x / norm for x in vector]
    return vector
