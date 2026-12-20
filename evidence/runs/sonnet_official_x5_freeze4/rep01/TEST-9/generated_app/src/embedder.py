from collections import Counter
import math
from typing import Dict, List
import json

def generate_embedding(text: str, idf_scores: Dict[str, float] = None) -> List[float]:
    words = text.lower().split()
    word_counts = Counter(words)
    
    if idf_scores is None:
        vocab = sorted(set(words))
        embedding = [word_counts.get(word, 0) for word in vocab]
    else:
        vocab = sorted(idf_scores.keys())
        tf_idf = {}
        total_words = len(words)
        
        for word in vocab:
            tf = word_counts.get(word, 0) / total_words if total_words > 0 else 0
            idf = idf_scores.get(word, 0)
            tf_idf[word] = tf * idf
        
        embedding = [tf_idf.get(word, 0) for word in vocab]
    
    return embedding

def compute_similarity(vec1: List[float], vec2: List[float]) -> float:
    if len(vec1) != len(vec2):
        min_len = min(len(vec1), len(vec2))
        vec1 = vec1[:min_len] + [0] * (max(len(vec1), len(vec2)) - min_len) if len(vec1) < len(vec2) else vec1[:min_len]
        vec2 = vec2[:min_len] + [0] * (max(len(vec1), len(vec2)) - min_len) if len(vec2) < len(vec1) else vec2[:min_len]
    
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    magnitude1 = math.sqrt(sum(a * a for a in vec1))
    magnitude2 = math.sqrt(sum(b * b for b in vec2))
    
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0
    
    return dot_product / (magnitude1 * magnitude2)
