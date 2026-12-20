from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Note:
    id: Optional[int] = field(default=None)
    title: str = field(default_factory=str)
    content: str = field(default_factory=str)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self):
        if not self.title:
            raise ValueError("Title cannot be empty")
        if not isinstance(self.created_at, datetime):
            raise TypeError("created_at must be a datetime instance")
        if not isinstance(self.updated_at, datetime):
            raise TypeError("updated_at must be a datetime instance")