from src.database import get_connection
from src.embeddings import generate_embedding, compute_similarity
from src.config import TOP_K_RESULTS
import pickle

def answer_question(question):
    if not question or not question.strip():
        print("Error: Question cannot be empty")
        return
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM chunks")
    chunk_count = cursor.fetchone()[0]
    
    if chunk_count == 0:
        print("No indexed documents found. Please index a folder first.")
        conn.close()
        return
    
    question_embedding_blob = generate_embedding(question)
    
    cursor.execute("""
        SELECT c.id, c.content, c.embedding_blob, d.filename, d.filepath
        FROM chunks c
        JOIN documents d ON c.document_id = d.id
    """)
    
    results = []
    
    for row in cursor.fetchall():
        chunk_id, chunk_content, chunk_embedding_blob, filename, filepath = row
        similarity = compute_similarity(question_embedding_blob, chunk_embedding_blob)
        results.append({
            'chunk_id': chunk_id,
            'content': chunk_content,
            'similarity': similarity,
            'filename': filename,
            'filepath': filepath
        })
    
    conn.close()
    
    results.sort(key=lambda x: x['similarity'], reverse=True)
    top_results = results[:TOP_K_RESULTS]
    
    print(f"\nTop {len(top_results)} results for: '{question}'\n")
    print("=" * 80)
    
    for i, result in enumerate(top_results, 1):
        print(f"\n[{i}] Similarity: {result['similarity']:.4f}")
        print(f"File: {result['filename']}")
        print(f"Path: {result['filepath']}")
        print(f"\nContent:\n{result['content'][:300]}..." if len(result['content']) > 300 else f"\nContent:\n{result['content']}")
        print("-" * 80)
