"""Embedding generation and similarity computation."""

import numpy as np
import pickle
from src.config import MODEL_NAME


class EmbeddingModel:
    """Wrapper for sentence-transformers model."""
    
    def __init__(self):
        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer(MODEL_NAME)
        except ImportError:
            raise ImportError(
                "sentence-transformers is required. Install with: pip install sentence-transformers"
            )
    
    def encode(self, text):
        """Generate embedding for a single text."""
        if isinstance(text, str):
            return self.model.encode(text, convert_to_numpy=True)
        return self.model.encode(text, convert_to_numpy=True)
    
    def encode_batch(self, texts):
        """Generate embeddings for multiple texts."""
        return self.model.encode(texts, convert_to_numpy=True)
    
    @staticmethod
    def serialize_embedding(embedding):
        """Serialize numpy array to bytes for storage."""
        return pickle.dumps(embedding)
    
    @staticmethod
    def deserialize_embedding(blob):
        """Deserialize bytes to numpy array."""
        return pickle.loads(blob)


def cosine_similarity(vec1, vec2):
    """Compute cosine similarity between two vectors."""
    vec1 = np.array(vec1)
    vec2 = np.array(vec2)
    
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return dot_product / (norm1 * norm2)
