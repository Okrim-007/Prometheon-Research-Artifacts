import numpy as np
from sentence_transformers import SentenceTransformer
from src.config import MODEL_NAME

class EmbeddingModel:
    _instance = None
    _model = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._model = SentenceTransformer(MODEL_NAME)
        return cls._instance
    
    def encode(self, texts):
        if isinstance(texts, str):
            texts = [texts]
        return self._model.encode(texts, convert_to_numpy=True)

def generate_embedding(text):
    model = EmbeddingModel()
    embedding = model.encode(text)
    if len(embedding.shape) == 2:
        embedding = embedding[0]
    return embedding

def compute_similarity(embedding1, embedding2):
    dot_product = np.dot(embedding1, embedding2)
    norm1 = np.linalg.norm(embedding1)
    norm2 = np.linalg.norm(embedding2)
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot_product / (norm1 * norm2)
