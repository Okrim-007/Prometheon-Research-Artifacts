"""Question answering using similarity search."""

from src.database import get_connection
from src.embeddings import EmbeddingModel, cosine_similarity
from src.config import TOP_K_RESULTS


def answer_question(question, top_k=None):
    """Answer a question using indexed documents.
    
    Args:
        question: The question to answer
        top_k: Number of top results to return (default from config)
    
    Returns:
        List of tuples (chunk_content, similarity_score, filename, filepath)
    """
    if top_k is None:
        top_k = TOP_K_RESULTS
    
    # Initialize embedding model
    model = EmbeddingModel()
    
    # Generate embedding for the question
    question_embedding = model.encode(question)
    
    # Get all chunks from database
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT c.content, c.embedding_blob, d.filename, d.filepath
        FROM chunks c
        JOIN documents d ON c.document_id = d.id
    """)
    
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("No indexed documents found. Please index a folder first.")
        return []
    
    # Compute similarities
    results = []
    for content, embedding_blob, filename, filepath in rows:
        chunk_embedding = model.deserialize_embedding(embedding_blob)
        similarity = cosine_similarity(question_embedding, chunk_embedding)
        results.append((content, similarity, filename, filepath))
    
    # Sort by similarity (descending)
    results.sort(key=lambda x: x[1], reverse=True)
    
    # Return top k results
    return results[:top_k]
