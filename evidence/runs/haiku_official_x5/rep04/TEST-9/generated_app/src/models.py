from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List

@dataclass
class Document:
    id: int
    title: str
    content: str
    created_at: datetime
    file_path: str

@dataclass
class Query:
    id: int
    question: str
    timestamp: datetime
    results: List[str] = field(default_factory=list)

@dataclass
class DocumentIndex:
    doc_id: int
    word: str
    position: int

@dataclass
class QueryHistory:
    query_id: int
    question: str
    answer: str
    timestamp: datetime
    relevance_score: float
