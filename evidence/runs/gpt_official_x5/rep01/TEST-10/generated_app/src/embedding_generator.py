from typing import List

# For deterministic embedding generation, we use a simple hash-based vector.
# This is a stub for real embedding generation.

def generate_embedding_vector(text: str) -> List[float]:
    """Generate a deterministic embedding vector from text content."""
    # Simple deterministic embedding: hash each character and normalize
    vector = [0.0] * 128
    for i, ch in enumerate(text):
        idx = i % 128
        vector[idx] += (ord(ch) % 256) / 256.0
    # Normalize vector
    norm = sum(x * x for x in vector) ** 0.5
    if norm > 0:
        vector = [x / norm for x in vector]
    return vector
