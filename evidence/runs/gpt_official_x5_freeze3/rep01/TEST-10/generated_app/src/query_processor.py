import time
from src.embedding import generate_embedding
from src.persistence import save_query, get_relevant_chunks


def process_query(query_text: str) -> str:
    """Generate embedding for query, find relevant chunks, and generate answer."""
    query_embedding = generate_embedding(query_text)
    timestamp = time.time()
    save_query(query_text, query_embedding, timestamp)
    relevant_chunks = get_relevant_chunks(query_embedding, top_k=5)
    if not relevant_chunks:
        return "No relevant information found."
    # Aggregate chunk texts
    aggregated_text = '\n---\n'.join(chunk for chunk, _ in relevant_chunks)
    # Simple answer generation: return aggregated text
    return aggregated_text
