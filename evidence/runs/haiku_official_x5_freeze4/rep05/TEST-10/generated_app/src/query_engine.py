from src.database import Database
from src.embedder import Embedder

class QueryEngine:
    def __init__(self, db=None):
        self.db = db or Database()
        self.embedder = Embedder()
    
    def retrieve_relevant_chunks(self, query, top_k=5):
        query_embedding = self.embedder.generate_embedding(query)
        all_chunks = self.db.get_all_chunks()
        
        scored_chunks = []
        for chunk_id, chunk_text, chunk_embedding in all_chunks:
            similarity = self.embedder.compute_similarity(query_embedding, chunk_embedding)
            scored_chunks.append((chunk_id, chunk_text, similarity))
        
        scored_chunks.sort(key=lambda x: x[2], reverse=True)
        return scored_chunks[:top_k]
    
    def answer_question(self, query):
        relevant_chunks = self.retrieve_relevant_chunks(query, top_k=3)
        
        if not relevant_chunks:
            return "No relevant information found in the indexed documents."
        
        context = "\n\n".join([chunk[1] for chunk in relevant_chunks])
        answer = f"Based on the indexed documents:\n\n{context}"
        return answer

def answer_question(query):
    engine = QueryEngine()
    return engine.answer_question(query)

def retrieve_relevant_chunks(query, top_k=5):
    engine = QueryEngine()
    return engine.retrieve_relevant_chunks(query, top_k)
