"""Data models for the document QA application."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Document:
    """Represents an indexed document."""
    id: Optional[int]
    path: str
    hash: str
    indexed_at: datetime
    chunk_count: int = 0


@dataclass
class Chunk:
    """Represents a text chunk from a document."""
    id: Optional[int]
    document_id: int
    content: str
    chunk_index: int
    keywords: str


@dataclass
class Query:
    """Represents a user query."""
    text: str
    keywords: list[str]


@dataclass
class QueryResult:
    """Represents a search result."""
    chunk_id: int
    document_path: str
    content: str
    score: float
    chunk_index: int
