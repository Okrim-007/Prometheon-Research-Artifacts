from typing import List

# For deterministic embedding generation, we use a simple hash-based vector.
# This is a stub implementation simulating embedding generation.

def _simple_hash_vector(text: str, dim: int = 128) -> List[float]:
    """Generate a deterministic pseudo-embedding vector from text."""
    import hashlib
    h = hashlib.sha256(text.encode('utf-8')).digest()
    # Expand or truncate to dim floats
    vector = []
    i = 0
    while len(vector) < dim:
        # Use 4 bytes at a time to make a float
        chunk = h[i:i+4]
        if len(chunk) < 4:
            # Rehash to get more bytes
            h = hashlib.sha256(h).digest()
            i = 0
            continue
        val = int.from_bytes(chunk, 'big')
        # Normalize to [0,1]
        vector.append((val % 10000) / 10000.0)
        i += 4
    return vector

def generate_embedding_for_text(text: str) -> List[float]:
    """Generate embedding vector for a text segment."""
    return _simple_hash_vector(text)

def generate_embedding_for_query(query: str) -> List[float]:
    """Generate embedding vector for a query string."""
    return _simple_hash_vector(query)
