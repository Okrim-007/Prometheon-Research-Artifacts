from src.database import get_connection, close_connection
from src.similarity import rank_chunks_by_relevance, tokenize
from src.chunking import chunk_text

def process_query(query_text):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, chunk_text FROM chunks')
    all_chunks = cursor.fetchall()
    close_connection(conn)
    
    chunk_texts = [chunk[1] for chunk in all_chunks]
    chunk_ids = [chunk[0] for chunk in all_chunks]
    
    ranked = rank_chunks_by_relevance(query_text, chunk_texts)
    return ranked, chunk_ids

def retrieve_top_k_chunks(query_text, k=3):
    ranked, chunk_ids = process_query(query_text)
    top_chunks = ranked[:k]
    
    result = []
    for score, idx, chunk in top_chunks:
        if score > 0:
            result.append({
                'chunk': chunk,
                'score': score,
                'chunk_id': chunk_ids[idx] if idx < len(chunk_ids) else None
            })
    
    return result

def construct_context(top_chunks):
    if not top_chunks:
        return "No relevant information found."
    
    context_parts = []
    for item in top_chunks:
        context_parts.append(item['chunk'])
    
    return "\n\n".join(context_parts)

def generate_answer(query_text, context):
    if context == "No relevant information found.":
        return "I could not find relevant information to answer your query."
    
    query_tokens = set(tokenize(query_text))
    context_tokens = tokenize(context)
    
    matching_tokens = [t for t in context_tokens if t in query_tokens]
    
    if matching_tokens:
        return f"Based on the documents: {context[:200]}..."
    else:
        return f"Here is relevant information: {context[:200]}..."
