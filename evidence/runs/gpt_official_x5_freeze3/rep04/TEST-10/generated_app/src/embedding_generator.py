from typing import List
import hashlib


def generate_embedding(text: str) -> List[float]:
    """Generate a deterministic embedding vector for the given text.
    This example uses a simple hash-based embedding for demonstration.
    """
    # Use SHA256 hash of the text
    h = hashlib.sha256(text.encode('utf-8')).digest()
    # Convert hash bytes to a list of floats in range [0,1]
    embedding = [b / 255.0 for b in h]
    return embedding
