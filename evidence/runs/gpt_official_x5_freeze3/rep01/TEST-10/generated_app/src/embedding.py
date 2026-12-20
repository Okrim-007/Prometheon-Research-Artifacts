import math


def generate_embedding(text: str) -> list[float]:
    """Generate a deterministic embedding vector for the given text.

    This example uses a simple character frequency vector normalized.
    """
    # Count character frequencies for ASCII letters a-z
    text = text.lower()
    freq = [0] * 26
    total = 0
    for ch in text:
        if 'a' <= ch <= 'z':
            idx = ord(ch) - ord('a')
            freq[idx] += 1
            total += 1
    if total == 0:
        return [0.0] * 26
    # Normalize frequencies
    embedding = [f / total for f in freq]
    return embedding
