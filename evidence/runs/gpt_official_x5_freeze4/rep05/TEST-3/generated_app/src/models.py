from dataclasses import dataclass
from typing import Optional

@dataclass
class Note:
    id: Optional[int]
    title: str
    content: str
    created_at: str

    def __post_init__(self):
        if not self.title or not self.title.strip():
            raise ValueError("Title must not be empty.")
        if not self.content or not self.content.strip():
            raise ValueError("Content must not be empty.")
        if not self.created_at or not self.created_at.strip():
            raise ValueError("created_at must not be empty.")
