from typing import List

def generate_embedding(text: str) -> List[float]:
    # Deterministic dummy embedding: vector of length 10 with normalized ord values
    vec = [float(ord(c)) for c in text[:10]]
    length = len(vec)
    if length == 0:
        return [0.0]*10
    norm = sum(vec) / length
    return [v / norm for v in vec]
