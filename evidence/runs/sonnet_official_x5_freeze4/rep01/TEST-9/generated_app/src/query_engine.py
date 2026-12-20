from typing import List, Dict, Any
from datetime import datetime
import json

from src.database import get_connection
from src.embedder import generate_embedding, compute_similarity
from src.config import DATABASE_PATH, TOP_K_RESULTS

def query_documents(query_text: str, top_k: int = TOP_K_RESULTS) -> List[Dict[str, Any]]:
    conn = get_connection(DATABASE_PATH)
    cursor = conn.cursor()
    
    executed_at = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO Query (query_text, executed_at) VALUES (?, ?)",
        (query_text, executed_at)
    )
    query_id = cursor.lastrowid
    
    query_embedding = generate_embedding(query_text)
    
    cursor.execute("SELECT id, content, embedding FROM DocumentChunk")
    chunks = cursor.fetchall()
    
    results = []
    for chunk in chunks:
        chunk_id = chunk['id']
        content = chunk['content']
        embedding_json = chunk['embedding']
        chunk_embedding = json.loads(embedding_json)
        
        similarity = compute_similarity(query_embedding, chunk_embedding)
        results.append({
            'chunk_id': chunk_id,
            'content': content,
            'similarity': similarity
        })
    
    results.sort(key=lambda x: x['similarity'], reverse=True)
    top_results = results[:top_k]
    
    for result in top_results:
        cursor.execute(
            "INSERT INTO QueryResult (query_id, chunk_id, similarity_score) VALUES (?, ?, ?)",
            (query_id, result['chunk_id'], result['similarity'])
        )
    
    conn.commit()
    return top_results
