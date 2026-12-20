from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Note:
    id: Optional[int]
    title: str
    content: str
    created_at: datetime
    updated_at: datetime

    @staticmethod
    def create_new(title: str, content: str) -> 'Note':
        now = datetime.utcnow()
        return Note(id=None, title=title, content=content, created_at=now, updated_at=now)
