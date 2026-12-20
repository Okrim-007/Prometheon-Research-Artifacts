import numpy as np
from typing import List

class EmbeddingModel:
    def __init__(self):
        # Simple bag-of-words embedding for demonstration
        # In production, use sentence-transformers or similar
        self.vocab = {}
        self.vocab_size = 0
        self.embedding_dim = 384
    
    def _tokenize(self, text: str) -> List[str]:
        # Simple tokenization
        return text.lower().split()
    
    def _build_vocab(self, tokens: List[str]):
        for token in tokens:
            if token not in self.vocab:
                self.vocab[token] = self.vocab_size
                self.vocab_size += 1
    
    def generate_embedding(self, text: str) -> List[float]:
        # Generate a simple embedding using character-based hashing
        # This is a deterministic, lightweight approach
        tokens = self._tokenize(text)
        self._build_vocab(tokens)
        
        # Create embedding vector
        embedding = np.zeros(self.embedding_dim)
        
        for token in tokens:
            # Use hash to distribute token influence across dimensions
            hash_val = hash(token)
            for i in range(self.embedding_dim):
                seed = hash_val + i
                np.random.seed(seed & 0xFFFFFFFF)
                embedding[i] += np.random.randn()
        
        # Normalize
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = embedding / norm
        
        return embedding.tolist()

def generate_embedding(text: str, model: EmbeddingModel) -> List[float]:
    return model.generate_embedding(text)
