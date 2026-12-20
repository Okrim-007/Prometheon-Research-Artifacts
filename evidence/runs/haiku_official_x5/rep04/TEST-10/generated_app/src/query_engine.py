from typing import List, Tuple
from src.database import Database
from src.embedder import generate_embedding, cosine_similarity
from src.config import TOP_K_RESULTS

def search_similar_chunks(db: Database, query_text: str, top_k: int = TOP_K_RESULTS) -> List[Tuple[str, float]]:
    """Search for chunks similar to query."""
    query_embedding = generate_embedding(query_text)
    results = db.get_embeddings_by_similarity(query_embedding, top_k)
    return [(chunk_text, score) for _, score, chunk_text in results]

def rank_results(results: List[Tuple[str, float]]) -> List[Tuple[str, float]]:
    """Rank results by similarity score."""
    return sorted(results, key=lambda x: x[1], reverse=True)

def answer_question(db: Database, question: str, top_k: int = TOP_K_RESULTS) -> str:
    """Generate answer based on similar chunks."""
    results = search_similar_chunks(db, question, top_k)
    
    if not results:
        return "No relevant documents found."
    
    answer = "Based on the indexed documents:\n\n"
    for i, (chunk, score) in enumerate(results, 1):
        answer += f"{i}. (Similarity: {score:.3f})\n{chunk[:200]}...\n\n"
    
    return answer
