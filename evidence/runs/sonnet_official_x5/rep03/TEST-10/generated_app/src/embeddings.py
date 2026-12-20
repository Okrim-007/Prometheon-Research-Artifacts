"""Embedding generation and similarity computation."""
import numpy as np
from typing import List
from src.config import EMBEDDING_MODEL

try:
    from sentence_transformers import SentenceTransformer
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SENTENCE_TRANSFORMERS_AVAILABLE = False
    print("Warning: sentence-transformers not available. Install with: pip install sentence-transformers")


class EmbeddingModel:
    """Wrapper for embedding model operations."""
    
    def __init__(self, model_name: str = EMBEDDING_MODEL):
        self.model_name = model_name
        self.model = None
        if SENTENCE_TRANSFORMERS_AVAILABLE:
            self.model = SentenceTransformer(model_name)
    
    def encode(self, text: str) -> List[float]:
        """Generate embedding for a text string."""
        if not self.model:
            # Fallback: return a simple hash-based pseudo-embedding
            return self._fallback_embedding(text)
        
        embedding = self.model.encode(text, convert_to_numpy=True)
        return embedding.tolist()
    
    def _fallback_embedding(self, text: str, dim: int = 384) -> List[float]:
        """Generate a deterministic pseudo-embedding when model is unavailable."""
        # Simple hash-based embedding for testing without sentence-transformers
        np.random.seed(hash(text) % (2**32))
        return np.random.randn(dim).tolist()


# Global model instance
_model_instance = None


def generate_embedding(text: str) -> List[float]:
    """Generate an embedding for the given text."""
    global _model_instance
    if _model_instance is None:
        _model_instance = EmbeddingModel()
    return _model_instance.encode(text)


def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    """Compute cosine similarity between two vectors."""
    v1 = np.array(vec1)
    v2 = np.array(vec2)
    
    dot_product = np.dot(v1, v2)
    norm1 = np.linalg.norm(v1)
    norm2 = np.linalg.norm(v2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return float(dot_product / (norm1 * norm2))
