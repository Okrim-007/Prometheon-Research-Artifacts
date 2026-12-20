import re
from collections import Counter

def tokenize(text):
    text = text.lower()
    tokens = re.findall(r'\b\w+\b', text)
    return tokens

def compute_similarity_score(query_tokens, chunk_tokens):
    if not query_tokens or not chunk_tokens:
        return 0.0
    
    query_counter = Counter(query_tokens)
    chunk_counter = Counter(chunk_tokens)
    
    intersection = sum((query_counter & chunk_counter).values())
    union = sum((query_counter | chunk_counter).values())
    
    if union == 0:
        return 0.0
    
    return intersection / union

def rank_chunks_by_relevance(query_text, chunks):
    query_tokens = tokenize(query_text)
    scored_chunks = []
    
    for idx, chunk in enumerate(chunks):
        chunk_tokens = tokenize(chunk)
        score = compute_similarity_score(query_tokens, chunk_tokens)
        scored_chunks.append((score, idx, chunk))
    
    scored_chunks.sort(reverse=True, key=lambda x: x[0])
    return scored_chunks
