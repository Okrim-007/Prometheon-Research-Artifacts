import re
import math
from typing import List, Dict, Any, Set
from collections import Counter
from src.models import DocumentChunkModel, QueryModel

def tokenize(text: str) -> List[str]:
    """Simple tokenization: lowercase and split on non-alphanumeric."""
    text = text.lower()
    tokens = re.findall(r'\b\w+\b', text)
    return tokens

def compute_tf(tokens: List[str]) -> Dict[str, float]:
    """Compute term frequency."""
    counter = Counter(tokens)
    total = len(tokens)
    return {term: count / total for term, count in counter.items()}

def compute_idf(all_chunks: List[Dict[str, Any]], query_terms: Set[str]) -> Dict[str, float]:
    """Compute inverse document frequency for query terms."""
    num_docs = len(all_chunks)
    doc_counts = Counter()
    
    for chunk in all_chunks:
        chunk_tokens = set(tokenize(chunk['content']))
        for term in query_terms:
            if term in chunk_tokens:
                doc_counts[term] += 1
    
    idf = {}
    for term in query_terms:
        if doc_counts[term] > 0:
            idf[term] = math.log(num_docs / doc_counts[term])
        else:
            idf[term] = 0
    
    return idf

def rank_results(chunks: List[Dict[str, Any]], query: str) -> List[Dict[str, Any]]:
    """Rank chunks by TF-IDF relevance to query."""
    query_tokens = tokenize(query)
    query_terms = set(query_tokens)
    
    if not query_terms:
        return []
    
    # Compute IDF
    idf = compute_idf(chunks, query_terms)
    
    # Score each chunk
    scored_chunks = []
    for chunk in chunks:
        chunk_tokens = tokenize(chunk['content'])
        tf = compute_tf(chunk_tokens)
        
        score = 0.0
        for term in query_terms:
            if term in tf:
                score += tf[term] * idf.get(term, 0)
        
        if score > 0:
            chunk_copy = chunk.copy()
            chunk_copy['score'] = score
            scored_chunks.append(chunk_copy)
    
    # Sort by score descending
    scored_chunks.sort(key=lambda x: x['score'], reverse=True)
    return scored_chunks

def search_chunks(query: str, limit: int = 10) -> List[Dict[str, Any]]:
    """Search for relevant chunks."""
    # Log query
    QueryModel.create(query)
    
    # Get all chunks
    all_chunks = DocumentChunkModel.search_all()
    
    if not all_chunks:
        return []
    
    # Rank and return top results
    ranked = rank_results(all_chunks, query)
    return ranked[:limit]
