from dataclasses import dataclass
from datetime import datetime

@dataclass
class Document:
    id: int
    path: str
    content: str
    last_modified: datetime

@dataclass
class Question:
    text: str
    timestamp: datetime

@dataclass
class Answer:
    text: str
    confidence: float
    timestamp: datetime

@dataclass
class Index:
    id: int
    document_id: int
    term: str
    frequency: int
    last_updated: datetime
