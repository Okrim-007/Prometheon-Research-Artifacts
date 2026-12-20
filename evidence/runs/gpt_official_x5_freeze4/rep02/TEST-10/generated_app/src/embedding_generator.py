from typing import List
import hashlib

def generate_embedding(text: str) -> List[float]:
    # Deterministic dummy embedding: hash the text and convert to floats
    # For demonstration, create a fixed-length vector of floats from hash digest
    h = hashlib.sha256(text.encode('utf-8')).digest()
    # Convert each byte to a float between 0 and 1
    embedding = [b / 255.0 for b in h]
    return embedding
