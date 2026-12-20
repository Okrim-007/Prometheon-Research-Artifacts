from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime


@dataclass
class Document:
    """Represents a document in the system."""
    id: Optional[int]
    file_path: str
    content_hash: str
    indexed_at: datetime
    file_size: int
    

@dataclass
class Chunk:
    """Represents a text chunk from a document."""
    id: Optional[int]
    document_id: int
    chunk_index: int
    content: str
    keywords: str
    

@dataclass
class Query:
    """Represents a user query."""
    text: str
    keywords: List[str]
    

@dataclass
class QueryResult:
    """Represents a search result."""
    chunk_id: int
    document_id: int
    file_path: str
    chunk_content: str
    relevance_score: float
    chunk_index: int
