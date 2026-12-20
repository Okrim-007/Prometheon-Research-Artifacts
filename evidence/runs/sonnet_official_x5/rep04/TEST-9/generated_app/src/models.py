from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Document:
    id: Optional[int]
    filepath: str
    filename: str
    indexed_at: datetime
    content_hash: str
    size_bytes: int


@dataclass
class DocumentChunk:
    id: Optional[int]
    document_id: int
    chunk_index: int
    content: str
    char_start: int
    char_end: int


@dataclass
class Query:
    query_text: str
    timestamp: datetime
    results_count: int
