from typing import List
import hashlib

# For deterministic embedding generation, we simulate embeddings by hashing the text and
# converting the hash digest into a fixed-length vector of floats.

def generate_embedding(text: str, dim: int = 128) -> List[float]:
    """Generate a deterministic embedding vector from the input text."""
    # Use SHA256 hash
    h = hashlib.sha256(text.encode('utf-8')).digest()
    # Expand or truncate to dim bytes
    repeated = (h * ((dim // len(h)) + 1))[:dim]
    # Convert bytes to floats in [0,1)
    embedding = [b / 256.0 for b in repeated]
    return embedding
