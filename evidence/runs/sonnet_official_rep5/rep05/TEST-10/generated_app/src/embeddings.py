import hashlib
import math
from src.config import EMBEDDING_DIM

def generate_embedding(text):
    text = text.lower().strip()
    words = text.split()
    
    embedding = [0.0] * EMBEDDING_DIM
    
    for word in words:
        hash_obj = hashlib.sha256(word.encode('utf-8'))
        hash_bytes = hash_obj.digest()
        
        for i in range(EMBEDDING_DIM):
            byte_index = i % len(hash_bytes)
            embedding[i] += (hash_bytes[byte_index] / 255.0) - 0.5
    
    magnitude = math.sqrt(sum(x * x for x in embedding))
    if magnitude > 0:
        embedding = [x / magnitude for x in embedding]
    
    return embedding

def compute_similarity(embedding1, embedding2):
    if len(embedding1) != len(embedding2):
        return 0.0
    
    dot_product = sum(a * b for a, b in zip(embedding1, embedding2))
    return max(0.0, min(1.0, dot_product))
