from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Note:
    """Data model representing a note entity."""
    id: Optional[int]
    title: str
    content: str
    created_at: datetime
    updated_at: datetime

    def __post_init__(self):
        if isinstance(self.created_at, str):
            self.created_at = datetime.fromisoformat(self.created_at)
        if isinstance(self.updated_at, str):
            self.updated_at = datetime.fromisoformat(self.updated_at)
