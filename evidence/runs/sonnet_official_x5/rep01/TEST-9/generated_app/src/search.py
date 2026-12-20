import math
from collections import Counter
from typing import List, Tuple
from src.models import DocumentChunkModel

def tokenize(text: str) -> List[str]:
    """Simple tokenization: lowercase and split on whitespace and punctuation."""
    import re
    text = text.lower()
    tokens = re.findall(r'\b\w+\b', text)
    return tokens

def compute_tf(tokens: List[str]) -> dict:
    """Compute term frequency."""
    counter = Counter(tokens)
    total = len(tokens)
    return {term: count / total for term, count in counter.items()}

def compute_idf(all_docs_tokens: List[List[str]]) -> dict:
    """Compute inverse document frequency."""
    num_docs = len(all_docs_tokens)
    doc_freq = Counter()
    
    for tokens in all_docs_tokens:
        unique_tokens = set(tokens)
        for token in unique_tokens:
            doc_freq[token] += 1
    
    idf = {}
    for term, freq in doc_freq.items():
        idf[term] = math.log(num_docs / freq)
    
    return idf

def compute_tfidf(tf: dict, idf: dict) -> dict:
    """Compute TF-IDF scores."""
    tfidf = {}
    for term, tf_val in tf.items():
        tfidf[term] = tf_val * idf.get(term, 0)
    return tfidf

def cosine_similarity(vec1: dict, vec2: dict) -> float:
    """Compute cosine similarity between two TF-IDF vectors."""
    common_terms = set(vec1.keys()) & set(vec2.keys())
    if not common_terms:
        return 0.0
    
    dot_product = sum(vec1[term] * vec2[term] for term in common_terms)
    
    mag1 = math.sqrt(sum(val ** 2 for val in vec1.values()))
    mag2 = math.sqrt(sum(val ** 2 for val in vec2.values()))
    
    if mag1 == 0 or mag2 == 0:
        return 0.0
    
    return dot_product / (mag1 * mag2)

def index_chunks() -> Tuple[List[Tuple], List[List[str]], dict]:
    """Build in-memory search index from database."""
    chunks = DocumentChunkModel.get_all()
    all_tokens = []
    
    for chunk in chunks:
        content = chunk[3]
        tokens = tokenize(content)
        all_tokens.append(tokens)
    
    idf = compute_idf(all_tokens) if all_tokens else {}
    
    return chunks, all_tokens, idf

def search_chunks(query: str, top_k: int = 5) -> List[Tuple[float, Tuple]]:
    """Search chunks using TF-IDF similarity."""
    chunks, all_tokens, idf = index_chunks()
    
    if not chunks:
        return []
    
    query_tokens = tokenize(query)
    query_tf = compute_tf(query_tokens)
    query_tfidf = compute_tfidf(query_tf, idf)
    
    results = []
    
    for idx, chunk in enumerate(chunks):
        doc_tokens = all_tokens[idx]
        doc_tf = compute_tf(doc_tokens)
        doc_tfidf = compute_tfidf(doc_tf, idf)
        
        similarity = cosine_similarity(query_tfidf, doc_tfidf)
        
        if similarity > 0:
            results.append((similarity, chunk))
    
    results.sort(reverse=True, key=lambda x: x[0])
    
    return results[:top_k]
