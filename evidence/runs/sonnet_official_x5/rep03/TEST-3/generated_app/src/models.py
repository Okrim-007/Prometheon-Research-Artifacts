from dataclasses import dataclass
from typing import Optional


@dataclass
class Note:
    id: Optional[int]
    title: str
    content: str
    created_at: str
    updated_at: str


NOTE_SCHEMA = """
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
)
"""
