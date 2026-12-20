from typing import List, Dict, Any
import numpy as np

from src.database import get_all_chunks, store_query
from src.embeddings import generate_embedding, cosine_similarity
from src.config import TOP_K_RESULTS


class QueryEngine:
    """Handles question answering through similarity search."""

    def __init__(self):
        self.chunks_cache = None

    def search_similar_chunks(self, query_embedding: np.ndarray, top_k: int = TOP_K_RESULTS) -> List[Dict[str, Any]]:
        """Search for most similar chunks to query embedding."""
        # Load all chunks if not cached
        if self.chunks_cache is None:
            self.chunks_cache = get_all_chunks()

        if not self.chunks_cache:
            return []

        # Calculate similarities
        similarities = []
        for chunk in self.chunks_cache:
            similarity = cosine_similarity(query_embedding, chunk['embedding'])
            similarities.append({
                'chunk_id': chunk['id'],
                'document_id': chunk['document_id'],
                'file_path': chunk['file_path'],
                'chunk_index': chunk['chunk_index'],
                'content': chunk['content'],
                'similarity': similarity
            })

        # Sort by similarity and return top-k
        similarities.sort(key=lambda x: x['similarity'], reverse=True)
        return similarities[:top_k]

    def answer_question(self, question: str, top_k: int = TOP_K_RESULTS) -> Dict[str, Any]:
        """Answer a question by finding similar chunks."""
        # Generate query embedding
        query_embedding = generate_embedding(question)

        # Store query
        query_id = store_query(question, query_embedding)

        # Search similar chunks
        results = self.search_similar_chunks(query_embedding, top_k)

        return {
            'query_id': query_id,
            'question': question,
            'results': results,
            'num_results': len(results)
        }
