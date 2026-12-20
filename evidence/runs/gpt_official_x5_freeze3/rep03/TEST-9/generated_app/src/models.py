from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime

@dataclass
class Document:
    id: int
    title: str
    path: str
    content: str
    created_at: datetime

@dataclass
class Index:
    id: int
    document_id: int
    vector: List[float]

@dataclass
class Query:
    id: int
    query_text: str
    created_at: datetime
    result_document_ids: List[int]
