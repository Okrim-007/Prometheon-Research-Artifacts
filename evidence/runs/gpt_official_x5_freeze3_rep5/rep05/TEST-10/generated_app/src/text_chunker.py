from typing import Iterator
from src.file_scanner import TextFile

# Chunk size and overlap can be tuned
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

def chunk_text(text_file: TextFile) -> Iterator[str]:
    text = text_file.content
    start = 0
    length = len(text)
    while start < length:
        end = min(start + CHUNK_SIZE, length)
        chunk = text[start:end]
        yield chunk
        if end == length:
            break
        start = end - CHUNK_OVERLAP
