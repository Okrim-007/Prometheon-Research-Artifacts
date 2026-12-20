import re
from typing import List, Dict
from collections import Counter

def extract_keywords(text: str) -> List[str]:
    """Extract keywords from text by tokenizing and filtering."""
    text = text.lower()
    words = re.findall(r'\b[a-z]{3,}\b', text)
    
    stopwords = {
        'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her',
        'was', 'one', 'our', 'out', 'day', 'get', 'has', 'him', 'his', 'how',
        'man', 'new', 'now', 'old', 'see', 'two', 'way', 'who', 'boy', 'did',
        'its', 'let', 'put', 'say', 'she', 'too', 'use', 'with', 'from', 'have',
        'this', 'that', 'will', 'your', 'what', 'when', 'make', 'like', 'time',
        'just', 'know', 'take', 'into', 'year', 'some', 'them', 'than', 'then',
        'these', 'could', 'other', 'would', 'there', 'their', 'which', 'about',
        'after', 'first', 'being', 'where', 'every', 'those', 'because', 'through'
    }
    
    return [w for w in words if w not in stopwords]

def compute_similarity(query: str, text: str) -> float:
    """Compute similarity score between query and text using term frequency."""
    query_keywords = extract_keywords(query)
    text_keywords = extract_keywords(text)
    
    if not query_keywords:
        return 0.0
    
    query_counter = Counter(query_keywords)
    text_counter = Counter(text_keywords)
    
    score = 0.0
    for word, count in query_counter.items():
        if word in text_counter:
            score += min(count, text_counter[word])
    
    max_score = sum(query_counter.values())
    return score / max_score if max_score > 0 else 0.0
