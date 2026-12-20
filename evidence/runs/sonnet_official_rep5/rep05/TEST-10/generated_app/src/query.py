import json
from src.database import get_connection
from src.embeddings import generate_embedding, compute_similarity
from src.config import TOP_K_RESULTS

def answer_question(question):
    if not question or not question.strip():
        print("Error: Question cannot be empty.")
        return
    
    question_embedding = generate_embedding(question)
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, chunk_text, embedding, document_id FROM embeddings')
    rows = cursor.fetchall()
    
    if not rows:
        print("No indexed documents found. Please index a folder first.")
        conn.close()
        return
    
    results = []
    
    for row in rows:
        chunk_id, chunk_text, embedding_json, document_id = row
        chunk_embedding = json.loads(embedding_json)
        similarity = compute_similarity(question_embedding, chunk_embedding)
        results.append((similarity, chunk_text, document_id, chunk_id))
    
    results.sort(reverse=True, key=lambda x: x[0])
    top_results = results[:TOP_K_RESULTS]
    
    print(f"\nTop {len(top_results)} results for: '{question}'\n")
    print("=" * 80)
    
    for rank, (similarity, chunk_text, document_id, chunk_id) in enumerate(top_results, 1):
        cursor.execute('SELECT file_path FROM documents WHERE id = ?', (document_id,))
        file_path = cursor.fetchone()[0]
        
        print(f"\nRank {rank} (Similarity: {similarity:.4f})")
        print(f"Source: {file_path}")
        print(f"Chunk ID: {chunk_id}")
        print(f"\n{chunk_text[:500]}..." if len(chunk_text) > 500 else f"\n{chunk_text}")
        print("-" * 80)
    
    conn.close()
