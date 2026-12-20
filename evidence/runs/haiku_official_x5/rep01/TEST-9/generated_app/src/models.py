from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Document:
    id: int
    title: str
    content: str
    created_at: datetime

@dataclass
class Query:
    id: int
    question: str
    answer: str
    document_id: int
    created_at: datetime

@dataclass
class DocumentIndex:
    document_id: int
    word: str
    frequency: int

@dataclass
class QueryHistory:
    id: int
    question: str
    answer: str
    document_id: int
    timestamp: datetime
