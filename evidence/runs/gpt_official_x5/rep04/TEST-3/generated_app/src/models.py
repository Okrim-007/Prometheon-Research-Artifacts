from dataclasses import dataclass
from datetime import datetime

@dataclass
class Note:
    id: int | None
    title: str
    content: str
    created_at: datetime
    updated_at: datetime

    def __post_init__(self):
        if not self.title:
            raise ValueError("Title cannot be empty")
        if not self.content:
            raise ValueError("Content cannot be empty")
        if not isinstance(self.created_at, datetime):
            raise TypeError("created_at must be a datetime instance")
        if not isinstance(self.updated_at, datetime):
            raise TypeError("updated_at must be a datetime instance")
