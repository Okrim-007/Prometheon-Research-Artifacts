"""Question answering and semantic search."""
import pickle
import numpy as np
from typing import List, Tuple
from src.database import Database
from src.embeddings import EmbeddingModel, cosine_similarity
from src.config import TOP_K


class QueryEngine:
    def __init__(self, db: Database, embedding_model: EmbeddingModel):
        self.db = db
        self.embedding_model = embedding_model

    def search_similar_chunks(self, query_embedding: np.ndarray, top_k: int = TOP_K) -> List[Tuple[int, float]]:
        """Find most similar chunks using cosine similarity."""
        chunks = self.db.get_all_chunks()
        
        if not chunks:
            return []

        similarities = []
        for chunk_id, chunk_text, embedding_blob in chunks:
            chunk_embedding = pickle.loads(embedding_blob)
            similarity = cosine_similarity(query_embedding, chunk_embedding)
            similarities.append((chunk_id, similarity))
        
        similarities.sort(key=lambda x: x[1], reverse=True)
        return similarities[:top_k]

    def answer_question(self, question: str, top_k: int = TOP_K) -> str:
        """Answer a question using semantic search."""
        query_embedding = self.embedding_model.encode(question)
        similar_chunks = self.search_similar_chunks(query_embedding, top_k)
        
        if not similar_chunks:
            answer = "No relevant information found in the indexed documents."
            self.db.insert_query(question, answer)
            return answer

        answer_parts = []
        answer_parts.append(f"Found {len(similar_chunks)} relevant passages:\n")
        
        for rank, (chunk_id, similarity) in enumerate(similar_chunks, 1):
            chunk_data = self.db.get_chunk_by_id(chunk_id)
            if chunk_data:
                answer_parts.append(f"\n[{rank}] Similarity: {similarity:.3f}")
                answer_parts.append(f"Source: {chunk_data['file_path']}")
                answer_parts.append(f"Text: {chunk_data['chunk_text'][:200]}...\n")
        
        answer = "".join(answer_parts)
        self.db.insert_query(question, answer)
        return answer
