"""Question embedding, similarity search, and result ranking."""

from typing import List, Dict, Any
import numpy as np

from src.database import Database, get_all_chunks
from src.embeddings import generate_embedding, compute_similarity
from src.config import DB_PATH, MODEL_NAME, TOP_K_RESULTS


def search_similar_chunks(question_embedding: List[float], 
                         chunks: List[Dict[str, Any]], 
                         top_k: int) -> List[Dict[str, Any]]:
    """Search for chunks most similar to the question embedding.
    
    Args:
        question_embedding: Embedding vector of the question
        chunks: List of all chunks with embeddings
        top_k: Number of top results to return
        
    Returns:
        List of top-k most similar chunks with similarity scores
    """
    if not chunks:
        return []
    
    # Compute similarity scores
    scored_chunks = []
    for chunk in chunks:
        similarity = compute_similarity(question_embedding, chunk['embedding'])
        scored_chunks.append({
            'chunk_id': chunk['id'],
            'document_id': chunk['document_id'],
            'chunk_index': chunk['chunk_index'],
            'content': chunk['content'],
            'file_path': chunk['file_path'],
            'similarity': similarity
        })
    
    # Sort by similarity (descending)
    scored_chunks.sort(key=lambda x: x['similarity'], reverse=True)
    
    # Return top-k results
    return scored_chunks[:top_k]


def answer_question(question: str) -> List[Dict[str, Any]]:
    """Answer a question using semantic search.
    
    Args:
        question: The question to answer
        
    Returns:
        List of relevant chunks with similarity scores and source attribution
    """
    # Generate question embedding
    question_embedding = generate_embedding(question, MODEL_NAME)
    
    # Retrieve all chunks from database
    with Database(DB_PATH) as db:
        chunks = get_all_chunks(db)
    
    if not chunks:
        print("No indexed documents found. Please index a folder first.")
        return []
    
    # Search for similar chunks
    results = search_similar_chunks(question_embedding, chunks, TOP_K_RESULTS)
    
    return results
