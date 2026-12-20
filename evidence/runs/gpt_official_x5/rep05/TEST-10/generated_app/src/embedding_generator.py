from typing import List

def generate_embedding_vector(text: str) -> List[float]:
    # Simple deterministic embedding: count of each ASCII character normalized
    counts = [0]*128
    total = 0
    for ch in text:
        code = ord(ch)
        if 0 <= code < 128:
            counts[code] += 1
            total += 1
    if total == 0:
        return [0.0]*128
    return [count/total for count in counts]
