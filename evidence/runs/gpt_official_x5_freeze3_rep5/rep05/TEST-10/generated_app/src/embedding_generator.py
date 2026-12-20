from typing import Sequence
import hashlib

# For deterministic embedding generation, we simulate embeddings by hashing text and
# converting to a fixed-length vector of floats.

EMBEDDING_DIM = 128

def _hash_to_embedding(text: str) -> list[float]:
    # Use sha256 hash, then convert to floats
    h = hashlib.sha256(text.encode('utf-8')).digest()
    # Repeat or truncate to EMBEDDING_DIM bytes
    repeated = (h * ((EMBEDDING_DIM // len(h)) + 1))[:EMBEDDING_DIM]
    return [b / 255.0 for b in repeated]

def generate_embedding(text: str) -> list[float]:
    return _hash_to_embedding(text)
