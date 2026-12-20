from typing import List, Optional
from datetime import datetime
from src.models import Note
from src.persistence import NoteRepository

class NoteService:
    def __init__(self, repository: NoteRepository):
        self.repository = repository

    def create_note(self, title: str, content: str) -> Note:
        note = Note.create_new(title, content)
        return self.repository.add(note)

    def get_note(self, note_id: int) -> Optional[Note]:
        return self.repository.get(note_id)

    def list_notes(self) -> List[Note]:
        return self.repository.list_all()

    def update_note(self, note_id: int, title: str, content: str) -> bool:
        existing = self.repository.get(note_id)
        if not existing:
            return False
        updated_note = Note(
            id=note_id,
            title=title,
            content=content,
            created_at=existing.created_at,
            updated_at=datetime.utcnow()
        )
        return self.repository.update(updated_note)

    def delete_note(self, note_id: int) -> bool:
        return self.repository.delete(note_id)
