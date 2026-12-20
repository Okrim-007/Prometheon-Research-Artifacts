from src.config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_text(text):
    if not text or len(text.strip()) == 0:
        return []
    
    chunks = []
    start = 0
    text_length = len(text)
    
    while start < text_length:
        end = start + CHUNK_SIZE
        chunk = text[start:end]
        
        if chunk.strip():
            chunks.append(chunk)
        
        start += CHUNK_SIZE - CHUNK_OVERLAP
        
        if start >= text_length:
            break
    
    return chunks if chunks else [text]
