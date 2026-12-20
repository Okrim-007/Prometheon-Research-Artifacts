from dataclasses import dataclass
from typing import Optional

@dataclass
class Note:
    id: Optional[int]
    title: str
    content: str

    def __post_init__(self):
        if not self.title or not isinstance(self.title, str):
            raise ValueError("Note title must be a non-empty string.")
        if not isinstance(self.content, str):
            raise ValueError("Note content must be a string.")
