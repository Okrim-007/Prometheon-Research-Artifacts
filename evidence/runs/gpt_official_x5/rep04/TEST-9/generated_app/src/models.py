from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass(frozen=True)
class Document:
    id: int
    path: str
    content: str
    last_modified: datetime

@dataclass(frozen=True)
class Query:
    text: str

@dataclass(frozen=True)
class Answer:
    query: Query
    results: list[str]
    generated_at: datetime
