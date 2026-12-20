"""Embedding generation using local sentence-transformers model."""

from typing import List
import numpy as np


class EmbeddingModel:
    """Wrapper for sentence-transformers model with lazy loading."""
    
    def __init__(self, model_name: str):
        self.model_name = model_name
        self._model = None
    
    @property
    def model(self):
        """Lazy load the model on first access."""
        if self._model is None:
            from sentence_transformers import SentenceTransformer
            self._model = SentenceTransformer(self.model_name)
        return self._model
    
    def encode(self, text: str) -> List[float]:
        """Generate embedding for text.
        
        Args:
            text: Input text
            
        Returns:
            Embedding vector as list of floats
        """
        embedding = self.model.encode(text, convert_to_numpy=True)
        return embedding.tolist()


# Global model instance
_model_instance = None


def generate_embedding(text: str, model_name: str) -> List[float]:
    """Generate embedding for text using the specified model.
    
    Args:
        text: Input text
        model_name: Name of the sentence-transformers model
        
    Returns:
        Embedding vector as list of floats
    """
    global _model_instance
    
    if _model_instance is None or _model_instance.model_name != model_name:
        _model_instance = EmbeddingModel(model_name)
    
    return _model_instance.encode(text)


def compute_similarity(embedding1: List[float], embedding2: List[float]) -> float:
    """Compute cosine similarity between two embeddings.
    
    Args:
        embedding1: First embedding vector
        embedding2: Second embedding vector
        
    Returns:
        Cosine similarity score between -1 and 1
    """
    vec1 = np.array(embedding1)
    vec2 = np.array(embedding2)
    
    # Compute cosine similarity
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return float(dot_product / (norm1 * norm2))
