from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Document:
    id: Optional[int] = None
    filename: str = ""
    content: str = ""
    created_at: Optional[datetime] = None

@dataclass
class Query:
    id: Optional[int] = None
    question: str = ""
    answer: str = ""
    document_id: Optional[int] = None
    created_at: Optional[datetime] = None

@dataclass
class DocumentIndex:
    id: Optional[int] = None
    document_id: int = 0
    word: str = ""
    position: int = 0

@dataclass
class QueryHistory:
    id: Optional[int] = None
    question: str = ""
    answer: str = ""
    timestamp: Optional[datetime] = None
