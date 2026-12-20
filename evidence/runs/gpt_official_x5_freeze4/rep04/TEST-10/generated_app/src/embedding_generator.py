from typing import List

# A simple deterministic embedding generator for demonstration.
# It converts text into a fixed-length vector of floats based on character codes.

def generate_embedding(text: str, dim: int = 128) -> List[float]:
    """Generate a deterministic embedding vector for the given text."""
    embedding = [0.0] * dim
    for i, ch in enumerate(text):
        idx = i % dim
        embedding[idx] += (ord(ch) % 256) / 256.0
    # Normalize embedding to range [0,1]
    max_val = max(embedding) if embedding else 1.0
    if max_val > 0:
        embedding = [x / max_val for x in embedding]
    return embedding
