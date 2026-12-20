from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Note:
    """Data model for a note entity."""
    id: Optional[int]
    title: str
    content: str
    created_at: datetime
    updated_at: datetime

    def __str__(self):
        return f"{self.title} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"
