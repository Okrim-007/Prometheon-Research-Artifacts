from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass(frozen=True)
class Document:
    id: int
    path: str
    content: str
    created_at: datetime

@dataclass(frozen=True)
class IndexEntry:
    id: int
    document_id: int
    token: str
    position: int

@dataclass(frozen=True)
class Query:
    text: str

@dataclass(frozen=True)
class Answer:
    document_id: int
    snippet: str
    confidence: float
