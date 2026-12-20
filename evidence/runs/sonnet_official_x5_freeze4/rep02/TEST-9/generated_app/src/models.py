from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Document:
    id: Optional[int]
    file_path: str
    file_hash: str
    indexed_at: Optional[str] = None

@dataclass
class Chunk:
    id: Optional[int]
    document_id: int
    content: str
    position: int
    keywords: str

@dataclass
class Query:
    id: Optional[int]
    query_text: str
    executed_at: Optional[str] = None
    result_count: int = 0

@dataclass
class QueryResult:
    chunk_id: int
    document_id: int
    file_path: str
    content: str
    position: int
    score: float
