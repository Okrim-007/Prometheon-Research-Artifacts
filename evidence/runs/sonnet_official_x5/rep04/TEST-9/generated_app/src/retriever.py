import re
from datetime import datetime
from typing import List, Tuple, Set
from src.database import get_connection


STOPWORDS = {
    'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
    'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
    'to', 'was', 'will', 'with', 'the', 'this', 'but', 'they', 'have',
    'had', 'what', 'when', 'where', 'who', 'which', 'why', 'how'
}


def extract_keywords(query_text: str) -> Set[str]:
    """Extract keywords from query text."""
    words = re.findall(r'\b\w+\b', query_text.lower())
    keywords = {w for w in words if w not in STOPWORDS and len(w) > 2}
    return keywords


def search_chunks(query_text: str, limit: int = 5) -> List[Tuple[int, str, str, int]]:
    """Search for relevant chunks based on keyword matching."""
    keywords = extract_keywords(query_text)
    
    if not keywords:
        return []
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT c.id, c.content, d.filename, c.document_id
        FROM chunks c
        JOIN documents d ON c.document_id = d.id
    """)
    
    rows = cursor.fetchall()
    conn.close()
    
    scored_chunks = []
    for chunk_id, content, filename, doc_id in rows:
        content_lower = content.lower()
        score = sum(1 for kw in keywords if kw in content_lower)
        if score > 0:
            scored_chunks.append((score, chunk_id, content, filename, doc_id))
    
    scored_chunks.sort(reverse=True, key=lambda x: x[0])
    
    return [(chunk_id, content, filename, doc_id) for _, chunk_id, content, filename, doc_id in scored_chunks[:limit]]


def generate_answer(query_text: str) -> str:
    """Generate answer based on retrieved chunks."""
    chunks = search_chunks(query_text, limit=3)
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO queries (query_text, timestamp, results_count) VALUES (?, ?, ?)",
        (query_text, datetime.now().isoformat(), len(chunks))
    )
    conn.commit()
    conn.close()
    
    if not chunks:
        return "No relevant information found in the indexed documents."
    
    answer_parts = [f"Based on the indexed documents, here are relevant excerpts:\n"]
    
    for idx, (chunk_id, content, filename, doc_id) in enumerate(chunks, 1):
        answer_parts.append(f"\n[{idx}] From {filename}:")
        answer_parts.append(content.strip())
        answer_parts.append("")
    
    return "\n".join(answer_parts)
