"""Embedding generation and vector operations."""
import numpy as np
from typing import List
from src.config import EMBEDDING_MODEL

try:
    from sentence_transformers import SentenceTransformer
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError:
    SENTENCE_TRANSFORMERS_AVAILABLE = False


class EmbeddingModel:
    def __init__(self, model_name: str = EMBEDDING_MODEL):
        self.model_name = model_name
        self.model = None
        if SENTENCE_TRANSFORMERS_AVAILABLE:
            self.model = SentenceTransformer(model_name)
        else:
            print("Warning: sentence-transformers not available. Using random embeddings.")

    def encode(self, text: str) -> np.ndarray:
        """Generate embedding for a single text."""
        if self.model:
            return self.model.encode(text, convert_to_numpy=True)
        else:
            # Fallback: random embedding for testing without sentence-transformers
            np.random.seed(hash(text) % (2**32))
            return np.random.randn(384).astype(np.float32)

    def encode_batch(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for multiple texts."""
        if self.model:
            return self.model.encode(texts, convert_to_numpy=True)
        else:
            return np.array([self.encode(text) for text in texts])


def generate_embedding(text: str, model: EmbeddingModel = None) -> np.ndarray:
    """Generate embedding for text using the provided or default model."""
    if model is None:
        model = EmbeddingModel()
    return model.encode(text)


def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """Compute cosine similarity between two vectors."""
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return float(dot_product / (norm1 * norm2))
