from dataclasses import dataclass
from datetime import datetime

@dataclass
class Note:
    id: int | None
    title: str
    content: str
    created_at: datetime

    def __post_init__(self):
        if not self.title:
            raise ValueError("Note title cannot be empty.")
        if not self.content:
            raise ValueError("Note content cannot be empty.")
        if not isinstance(self.created_at, datetime):
            raise TypeError("created_at must be a datetime instance.")
