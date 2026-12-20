"""Query processing and answer retrieval."""
import pickle
from typing import List, Tuple
from src.database import Database
from src.embeddings import generate_embedding, cosine_similarity
from src.config import TOP_K


class QueryEngine:
    """Handles question answering using semantic search."""
    
    def __init__(self, db: Database):
        self.db = db
    
    def search_similar_chunks(self, query_embedding: List[float], top_k: int = TOP_K) -> List[Tuple[int, float, str]]:
        """Find the most similar chunks to the query."""
        all_chunks = self.db.get_all_chunks()
        
        if not all_chunks:
            return []
        
        similarities = []
        
        for chunk_id, chunk_text, embedding_blob in all_chunks:
            # Deserialize embedding
            chunk_embedding = pickle.loads(embedding_blob)
            
            # Compute similarity
            similarity = cosine_similarity(query_embedding, chunk_embedding)
            similarities.append((chunk_id, similarity, chunk_text))
        
        # Sort by similarity (descending)
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        # Return top-k results
        return similarities[:top_k]
    
    def answer_question(self, question: str, top_k: int = TOP_K) -> dict:
        """Answer a question using semantic search."""
        # Generate query embedding
        query_embedding = generate_embedding(question)
        
        # Search for similar chunks
        results = self.search_similar_chunks(query_embedding, top_k)
        
        if not results:
            return {
                'question': question,
                'answer': 'No relevant information found in the indexed documents.',
                'sources': []
            }
        
        # Format results
        sources = []
        for chunk_id, similarity, chunk_text in results:
            chunk_info = self.db.get_chunk_by_id(chunk_id)
            if chunk_info:
                sources.append({
                    'file': chunk_info['file_path'],
                    'chunk_index': chunk_info['chunk_index'],
                    'similarity': round(similarity, 4),
                    'text': chunk_text[:200] + '...' if len(chunk_text) > 200 else chunk_text
                })
        
        # Construct answer from top result
        top_chunk = results[0][2]
        answer = f"Based on the indexed documents:\n\n{top_chunk}"
        
        # Log query
        result_summary = f"Found {len(results)} relevant chunks"
        self.db.insert_query(question, result_summary)
        
        return {
            'question': question,
            'answer': answer,
            'sources': sources
        }


def answer_question(question: str) -> dict:
    """Convenience function to answer a question."""
    with Database() as db:
        engine = QueryEngine(db)
        return engine.answer_question(question)
