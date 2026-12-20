from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Document:
    id: int
    name: str
    content: str
    created_at: datetime

@dataclass
class Query:
    id: int
    question: str
    answer: str
    document_id: int
    relevance_score: float
    created_at: datetime

@dataclass
class DocumentIndex:
    document_id: int
    word_freq: dict

@dataclass
class QueryHistory:
    id: int
    question: str
    answer: str
    document_id: int
    relevance_score: float
    created_at: datetime
