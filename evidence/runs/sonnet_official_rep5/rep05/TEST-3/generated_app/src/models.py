from datetime import datetime
from typing import Optional


class Note:
    """Data model representing a note entity."""
    
    def __init__(
        self,
        title: str,
        content: str,
        id: Optional[int] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None
    ):
        self.id = id
        self.title = title
        self.content = content
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    def validate(self) -> bool:
        """Validate note data."""
        if not self.title or not self.title.strip():
            return False
        if not self.content or not self.content.strip():
            return False
        return True
    
    def to_dict(self) -> dict:
        """Convert note to dictionary representation."""
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @classmethod
    def from_row(cls, row: tuple) -> 'Note':
        """Create Note instance from database row."""
        id, title, content, created_at_str, updated_at_str = row
        created_at = datetime.fromisoformat(created_at_str) if created_at_str else None
        updated_at = datetime.fromisoformat(updated_at_str) if updated_at_str else None
        return cls(
            id=id,
            title=title,
            content=content,
            created_at=created_at,
            updated_at=updated_at
        )
