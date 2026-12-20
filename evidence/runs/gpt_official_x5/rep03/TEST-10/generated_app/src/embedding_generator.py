from typing import List
import hashlib

# For demonstration, generate a deterministic embedding vector from text by hashing
# and converting hash bytes to floats in range [0,1].
# Embedding dimension fixed to 16.

EMBEDDING_DIM = 16

def generate_embedding(text: str) -> List[float]:
    # Use sha256 hash of text
    h = hashlib.sha256(text.encode('utf-8')).digest()
    # Use first EMBEDDING_DIM bytes to generate floats
    embedding = [(b / 255.0) for b in h[:EMBEDDING_DIM]]
    return embedding
