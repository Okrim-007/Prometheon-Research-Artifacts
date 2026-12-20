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

    @staticmethod
    def from_row(row: tuple) -> 'Note':
        """Create Note instance from database row tuple."""
        return Note(
            id=row[0],
            title=row[1],
            content=row[2],
            created_at=datetime.fromisoformat(row[3]),
            updated_at=datetime.fromisoformat(row[4])
        )
