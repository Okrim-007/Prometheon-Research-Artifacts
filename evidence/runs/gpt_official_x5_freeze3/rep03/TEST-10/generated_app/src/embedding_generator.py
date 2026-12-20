from typing import List
import hashlib

# For deterministic embeddings, we simulate embeddings by hashing text segments and queries
# and converting the hash digest into a fixed-length vector of floats.

EMBEDDING_DIM = 128


def _text_to_embedding(text: str) -> List[float]:
    # Use SHA256 hash, then convert to floats in [0,1)
    h = hashlib.sha256(text.encode('utf-8')).digest()
    # We need EMBEDDING_DIM floats, each from 2 bytes (16 bits) -> 2*128=256 bytes needed
    # SHA256 digest is 32 bytes, so repeat hashing with salt to get enough bytes
    bytes_needed = EMBEDDING_DIM * 2
    full_bytes = b''
    counter = 0
    while len(full_bytes) < bytes_needed:
        h = hashlib.sha256(h + counter.to_bytes(2, 'little')).digest()
        full_bytes += h
        counter += 1
    full_bytes = full_bytes[:bytes_needed]
    embedding = []
    for i in range(EMBEDDING_DIM):
        two_bytes = full_bytes[2*i:2*i+2]
        val = int.from_bytes(two_bytes, 'little')
        embedding.append(val / 65536)  # normalize to [0,1)
    return embedding


def generate_text_segment_embeddings(text_segments: List[str]) -> List[List[float]]:
    return [_text_to_embedding(segment) for segment in text_segments]


def generate_query_embedding(query: str) -> List[float]:
    return _text_to_embedding(query)
