from dataclasses import dataclass
from typing import List

@dataclass
class Document:
    id: str
    path: str
    content: str
    chunk_index: int

@dataclass
class Embedding:
    id: str
    document_id: str
    vector: List[float]
    chunk_text: str

@dataclass
class Index:
    name: str
    document_count: int
    chunk_count: int
    created_at: str

@dataclass
class Query:
    text: str
    embedding: List[float]
