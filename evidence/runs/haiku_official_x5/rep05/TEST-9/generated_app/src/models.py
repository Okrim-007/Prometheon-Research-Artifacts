from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Document:
    id: Optional[int] = None
    title: str = ""
    content: str = ""
    file_path: str = ""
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
    document_id: int
    word: str
    frequency: int

@dataclass
class QueryHistory:
    id: Optional[int] = None
    question: str = ""
    answer: str = ""
    timestamp: Optional[datetime] = None
