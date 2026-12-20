from typing import List, Dict
from src.database import Database
from src.embedder import generate_embedding, cosine_similarity
from src.config import TOP_K_RESULTS
import uuid

def search_similar_chunks(query_text: str, db: Database, top_k: int = TOP_K_RESULTS) -> List[Dict]:
    """Search for chunks similar to query."""
    query_embedding = generate_embedding(query_text)
    results = db.get_embeddings_by_similarity(query_embedding, top_k)
    
    formatted_results = []
    for emb_id, doc_id, chunk_text, similarity in results:
        formatted_results.append({
            'embedding_id': emb_id,
            'document_id': doc_id,
            'chunk_text': chunk_text,
            'similarity_score': round(similarity, 4)
        })
    
    return formatted_results

def rank_results(results: List[Dict]) -> List[Dict]:
    """Rank results by similarity score."""
    return sorted(results, key=lambda x: x['similarity_score'], reverse=True)

def answer_question(question: str, db: Database = None) -> Dict:
    """Answer a question using semantic search."""
    if db is None:
        db = Database()
    
    results = search_similar_chunks(question, db)
    ranked_results = rank_results(results)
    
    query_id = str(uuid.uuid4())
    db.store_query_result(query_id, question, ranked_results)
    
    return {
        'query_id': query_id,
        'question': question,
        'results': ranked_results,
        'result_count': len(ranked_results)
    }
