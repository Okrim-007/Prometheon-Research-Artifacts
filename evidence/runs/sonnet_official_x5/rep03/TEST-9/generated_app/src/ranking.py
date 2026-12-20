import re
import math
from collections import Counter


def rank_chunks(enriched_chunks, query_terms):
    if not enriched_chunks or not query_terms:
        return []
    
    # Calculate TF-IDF scores
    total_chunks = len(enriched_chunks)
    
    # Document frequency for each term
    df = Counter()
    for item in enriched_chunks:
        chunk_text = item['chunk']['chunk_text'].lower()
        terms_in_chunk = set()
        for term in query_terms:
            if term in chunk_text:
                terms_in_chunk.add(term)
        for term in terms_in_chunk:
            df[term] += 1
    
    # Calculate IDF
    idf = {}
    for term in query_terms:
        if df[term] > 0:
            idf[term] = math.log(total_chunks / df[term])
        else:
            idf[term] = 0
    
    # Calculate TF-IDF score for each chunk
    scored_chunks = []
    for item in enriched_chunks:
        chunk_text = item['chunk']['chunk_text'].lower()
        tokens = re.findall(r'\b\w+\b', chunk_text)
        tf = Counter(tokens)
        
        score = 0.0
        for term in query_terms:
            if term in tf:
                # TF-IDF score
                term_score = (tf[term] / len(tokens)) * idf[term]
                score += term_score
        
        scored_chunks.append({
            'chunk': item['chunk'],
            'document': item['document'],
            'score': score
        })
    
    # Sort by score descending
    scored_chunks.sort(key=lambda x: x['score'], reverse=True)
    
    return scored_chunks
