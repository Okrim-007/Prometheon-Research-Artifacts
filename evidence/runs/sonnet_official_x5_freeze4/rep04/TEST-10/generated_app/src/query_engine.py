import json
from typing import List, Dict
from src.database import Database
from src.embeddings import EmbeddingModel
from src.similarity import cosine_similarity, find_top_k

def answer_question(question: str, db_path: str, embedding_model: EmbeddingModel, top_k: int = 5) -> List[Dict]:
    """
    Generate embedding for question and find most similar chunks.
    """
    db = Database(db_path)
    db.connect()
    
    # Generate question embedding
    question_embedding = embedding_model.generate_embedding(question)
    question_embedding_json = json.dumps(question_embedding)
    
    # Store query
    db.execute(
        "INSERT INTO queries (question, embedding) VALUES (?, ?)",
        (question, question_embedding_json)
    )
    
    # Retrieve all chunks with embeddings
    chunks = db.fetch_all("""
        SELECT c.id, c.text, c.embedding, d.file_path
        FROM chunks c
        JOIN documents d ON c.document_id = d.id
    """)
    
    if not chunks:
        db.close()
        return []
    
    # Calculate similarities
    similarities = []
    for chunk in chunks:
        chunk_embedding = json.loads(chunk['embedding'])
        similarity = cosine_similarity(question_embedding, chunk_embedding)
        similarities.append({
            'id': chunk['id'],
            'text': chunk['text'],
            'document': chunk['file_path'],
            'score': similarity
        })
    
    # Find top-k results
    top_results = find_top_k(similarities, top_k)
    
    db.close()
    return top_results
