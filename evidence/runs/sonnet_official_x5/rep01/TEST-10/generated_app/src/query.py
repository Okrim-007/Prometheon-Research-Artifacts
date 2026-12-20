import pickle
from src.database import get_connection
from src.embeddings import generate_embedding, compute_similarity
from src.config import TOP_K_RESULTS

def answer_question(question):
    conn = get_connection()
    cursor = conn.cursor()
    
    question_embedding = generate_embedding(question)
    
    cursor.execute('SELECT id, content, embedding_blob, document_id FROM chunks')
    chunks = cursor.fetchall()
    
    if not chunks:
        print("No indexed documents found. Please index a folder first.")
        conn.close()
        return
    
    similarities = []
    for chunk_id, content, embedding_blob, document_id in chunks:
        chunk_embedding = pickle.loads(embedding_blob)
        similarity = compute_similarity(question_embedding, chunk_embedding)
        similarities.append((similarity, chunk_id, content, document_id))
    
    similarities.sort(reverse=True, key=lambda x: x[0])
    top_results = similarities[:TOP_K_RESULTS]
    
    print(f"\nTop {len(top_results)} results for: '{question}'\n")
    print("=" * 80)
    
    for rank, (similarity, chunk_id, content, document_id) in enumerate(top_results, 1):
        cursor.execute('SELECT filepath, filename FROM documents WHERE id = ?', (document_id,))
        filepath, filename = cursor.fetchone()
        
        print(f"\nRank {rank} (Similarity: {similarity:.4f})")
        print(f"File: {filename}")
        print(f"Path: {filepath}")
        print(f"Content preview: {content[:200]}..." if len(content) > 200 else f"Content: {content}")
        print("-" * 80)
    
    conn.close()
