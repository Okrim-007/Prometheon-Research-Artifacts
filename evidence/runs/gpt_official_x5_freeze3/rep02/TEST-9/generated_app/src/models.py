from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Document:
    id: Optional[int] = None
    title: str = ""
    content: str = ""
    created_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self):
        if not self.title:
            raise ValueError("Document title cannot be empty")
        if not self.content:
            raise ValueError("Document content cannot be empty")

@dataclass
class Index:
    id: Optional[int] = None
    document_id: int = 0
    vector: bytes = b""
    created_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self):
        if self.document_id <= 0:
            raise ValueError("Index must be associated with a valid document_id")
        if not self.vector:
            raise ValueError("Index vector cannot be empty")

@dataclass
class Query:
    id: Optional[int] = None
    query_text: str = ""
    response_text: str = ""
    created_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self):
        if not self.query_text:
            raise ValueError("Query text cannot be empty")
        if not self.response_text:
            raise ValueError("Response text cannot be empty")
