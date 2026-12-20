import numpy as np
from typing import List, Optional
import re
from collections import Counter
import math

from src.config import EMBEDDING_DIM


class EmbeddingModel:
    """Embedding model with fallback to TF-IDF."""

    def __init__(self):
        self.use_transformer = False
        self.model = None
        self.vocabulary = {}
        self.idf_scores = {}
        self.embedding_dim = EMBEDDING_DIM

        # Try to load sentence-transformers
        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            self.use_transformer = True
            self.embedding_dim = 384  # all-MiniLM-L6-v2 dimension
        except ImportError:
            # Fallback to TF-IDF
            self.use_transformer = False

    def fit_vocabulary(self, documents: List[str]):
        """Build vocabulary and IDF scores from documents (for TF-IDF fallback)."""
        if self.use_transformer:
            return

        # Tokenize all documents
        all_tokens = []
        doc_tokens = []
        for doc in documents:
            tokens = self._tokenize(doc)
            doc_tokens.append(set(tokens))
            all_tokens.extend(tokens)

        # Build vocabulary
        unique_tokens = sorted(set(all_tokens))
        self.vocabulary = {token: idx for idx, token in enumerate(unique_tokens)}
        self.embedding_dim = min(len(self.vocabulary), EMBEDDING_DIM)

        # Calculate IDF scores
        num_docs = len(documents)
        for token in self.vocabulary:
            doc_count = sum(1 for doc_set in doc_tokens if token in doc_set)
            self.idf_scores[token] = math.log((num_docs + 1) / (doc_count + 1)) + 1

    def _tokenize(self, text: str) -> List[str]:
        """Simple tokenization."""
        text = text.lower()
        tokens = re.findall(r'\b\w+\b', text)
        return tokens

    def _tfidf_embedding(self, text: str) -> np.ndarray:
        """Generate TF-IDF based embedding."""
        tokens = self._tokenize(text)
        token_counts = Counter(tokens)
        total_tokens = len(tokens)

        # Create sparse vector
        vector = np.zeros(len(self.vocabulary))
        for token, count in token_counts.items():
            if token in self.vocabulary:
                tf = count / max(total_tokens, 1)
                idf = self.idf_scores.get(token, 1.0)
                vector[self.vocabulary[token]] = tf * idf

        # Reduce dimensionality if needed
        if len(vector) > self.embedding_dim:
            # Simple truncation to top dimensions by value
            top_indices = np.argsort(vector)[-self.embedding_dim:]
            reduced = np.zeros(self.embedding_dim)
            for new_idx, old_idx in enumerate(sorted(top_indices)):
                reduced[new_idx] = vector[old_idx]
            vector = reduced
        elif len(vector) < self.embedding_dim:
            # Pad with zeros
            vector = np.pad(vector, (0, self.embedding_dim - len(vector)))

        # Normalize
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = vector / norm

        return vector

    def encode(self, text: str) -> np.ndarray:
        """Generate embedding for text."""
        if self.use_transformer:
            embedding = self.model.encode(text, convert_to_numpy=True)
            return embedding.astype(np.float32)
        else:
            return self._tfidf_embedding(text).astype(np.float32)


# Global model instance
_model_instance: Optional[EmbeddingModel] = None


def get_model() -> EmbeddingModel:
    """Get or create global model instance."""
    global _model_instance
    if _model_instance is None:
        _model_instance = EmbeddingModel()
    return _model_instance


def generate_embedding(text: str) -> np.ndarray:
    """Generate embedding for text using global model."""
    model = get_model()
    return model.encode(text)


def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """Calculate cosine similarity between two vectors."""
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return float(dot_product / (norm1 * norm2))
