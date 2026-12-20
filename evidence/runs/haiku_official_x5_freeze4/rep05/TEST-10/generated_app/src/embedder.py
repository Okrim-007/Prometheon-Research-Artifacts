import hashlib
import math

class Embedder:
    def __init__(self, dim=128):
        self.dim = dim
    
    def generate_embedding(self, text):
        text = text.lower().strip()
        if not text:
            return [0.0] * self.dim
        
        words = text.split()
        embedding = [0.0] * self.dim
        
        for word in words:
            hash_val = int(hashlib.md5(word.encode()).hexdigest(), 16)
            for i in range(self.dim):
                embedding[i] += math.sin((hash_val + i) * 0.1) * 0.1
        
        norm = math.sqrt(sum(x**2 for x in embedding))
        if norm > 0:
            embedding = [x / norm for x in embedding]
        
        return embedding
    
    def compute_similarity(self, emb1, emb2):
        if len(emb1) != len(emb2):
            return 0.0
        
        dot_product = sum(a * b for a, b in zip(emb1, emb2))
        norm1 = math.sqrt(sum(x**2 for x in emb1))
        norm2 = math.sqrt(sum(x**2 for x in emb2))
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return dot_product / (norm1 * norm2)

def generate_embedding(text, dim=128):
    embedder = Embedder(dim)
    return embedder.generate_embedding(text)

def compute_similarity(emb1, emb2):
    embedder = Embedder()
    return embedder.compute_similarity(emb1, emb2)
