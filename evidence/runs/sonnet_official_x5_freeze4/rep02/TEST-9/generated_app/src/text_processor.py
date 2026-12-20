import hashlib
import re
from collections import Counter
from src.config import Config

class TextProcessor:
    def compute_hash(self, text):
        return hashlib.sha256(text.encode('utf-8')).hexdigest()
    
    def chunk_text(self, text):
        words = text.split()
        chunks = []
        
        if len(words) <= Config.CHUNK_SIZE:
            return [text]
        
        i = 0
        while i < len(words):
            chunk_words = words[i:i + Config.CHUNK_SIZE]
            chunks.append(' '.join(chunk_words))
            i += Config.CHUNK_SIZE - Config.CHUNK_OVERLAP
        
        return chunks
    
    def extract_keywords(self, text):
        text_lower = text.lower()
        words = re.findall(r'\b[a-z]+\b', text_lower)
        
        filtered = [
            word for word in words 
            if len(word) >= Config.MIN_KEYWORD_LENGTH 
            and word not in Config.STOPWORDS
        ]
        
        word_counts = Counter(filtered)
        top_keywords = [word for word, count in word_counts.most_common(20)]
        
        return top_keywords
    
    def tokenize(self, text):
        text_lower = text.lower()
        words = re.findall(r'\b[a-z]+\b', text_lower)
        return [
            word for word in words 
            if len(word) >= Config.MIN_KEYWORD_LENGTH 
            and word not in Config.STOPWORDS
        ]
