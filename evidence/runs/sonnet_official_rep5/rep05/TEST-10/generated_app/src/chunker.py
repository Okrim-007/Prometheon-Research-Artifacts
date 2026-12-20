from src.config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_text(text):
    if not text or not text.strip():
        return []
    
    words = text.split()
    chunks = []
    
    if len(words) <= CHUNK_SIZE:
        return [text]
    
    start = 0
    while start < len(words):
        end = min(start + CHUNK_SIZE, len(words))
        chunk = ' '.join(words[start:end])
        chunks.append(chunk)
        
        if end >= len(words):
            break
        
        start += CHUNK_SIZE - CHUNK_OVERLAP
    
    return chunks
