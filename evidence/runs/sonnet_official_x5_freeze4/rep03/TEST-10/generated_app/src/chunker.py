"""Text chunking logic with configurable chunk size and overlap."""

from dataclasses import dataclass
from typing import List


@dataclass
class ChunkConfig:
    """Configuration for text chunking."""
    chunk_size: int
    chunk_overlap: int


def chunk_text(text: str, config: ChunkConfig) -> List[str]:
    """Split text into overlapping chunks.
    
    Args:
        text: The text to chunk
        config: Chunking configuration
        
    Returns:
        List of text chunks
    """
    if not text:
        return []
    
    chunks = []
    start = 0
    text_length = len(text)
    
    while start < text_length:
        end = start + config.chunk_size
        chunk = text[start:end]
        
        if chunk:
            chunks.append(chunk)
        
        # Move forward by chunk_size minus overlap
        start += config.chunk_size - config.chunk_overlap
        
        # Prevent infinite loop if overlap >= chunk_size
        if config.chunk_overlap >= config.chunk_size and start <= 0:
            start = config.chunk_size
    
    return chunks
