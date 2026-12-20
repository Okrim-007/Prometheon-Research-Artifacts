from typing import List
import hashlib


def generate_embedding(text: str) -> List[float]:
    """Generate a deterministic embedding vector for the given text.

    This is a stub embedding generator using a hash function to produce a fixed-length vector.
    """
    # Use SHA256 hash of text to generate a vector of floats
    hash_bytes = hashlib.sha256(text.encode('utf-8')).digest()
    # Convert each byte to a float between 0 and 1
    embedding = [b / 255.0 for b in hash_bytes]
    return embedding
