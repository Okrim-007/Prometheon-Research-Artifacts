import numpy as np
import pickle
from sentence_transformers import SentenceTransformer
from src.config import MODEL_NAME

class EmbeddingModel:
    _instance = None
    _model = None
    
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    def __init__(self):
        if EmbeddingModel._model is None:
            EmbeddingModel._model = SentenceTransformer(MODEL_NAME)
    
    def encode(self, texts):
        if isinstance(texts, str):
            texts = [texts]
        return EmbeddingModel._model.encode(texts, convert_to_numpy=True)

def generate_embedding(text):
    model = EmbeddingModel.get_instance()
    embedding = model.encode(text)
    if len(embedding.shape) == 2:
        embedding = embedding[0]
    return pickle.dumps(embedding)

def compute_similarity(embedding1_blob, embedding2_blob):
    emb1 = pickle.loads(embedding1_blob)
    emb2 = pickle.loads(embedding2_blob)
    
    dot_product = np.dot(emb1, emb2)
    norm1 = np.linalg.norm(emb1)
    norm2 = np.linalg.norm(emb2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return dot_product / (norm1 * norm2)
