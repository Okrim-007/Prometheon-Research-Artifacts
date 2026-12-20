from dataclasses import dataclass
from typing import Optional

@dataclass
class Note:
    id: Optional[int]
    title: str
    content: str

    def __post_init__(self):
        if not self.title or not self.title.strip():
            raise ValueError("Note title must not be empty.")
        if not isinstance(self.title, str):
            raise TypeError("Note title must be a string.")
        if not isinstance(self.content, str):
            raise TypeError("Note content must be a string.")
