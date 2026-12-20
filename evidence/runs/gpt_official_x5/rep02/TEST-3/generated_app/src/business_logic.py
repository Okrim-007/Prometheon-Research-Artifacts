from datetime import datetime
from typing import Optional, List
from src.models import Note
from src.persistence import NoteRepository

class NoteService:
    def __init__(self, repository: NoteRepository):
        self.repository = repository

    def create_note(self, title: str, content: str) -> Note:
        now = datetime.utcnow()
        note = Note(title=title, content=content, created_at=now, updated_at=now)
        return self.repository.add(note)

    def get_note(self, note_id: int) -> Optional[Note]:
        return self.repository.get(note_id)

    def list_notes(self) -> List[Note]:
        return self.repository.list_all()

    def update_note(self, note_id: int, title: Optional[str] = None, content: Optional[str] = None) -> Optional[Note]:
        note = self.repository.get(note_id)
        if note is None:
            return None
        updated = False
        if title is not None and title != note.title:
            note.title = title
            updated = True
        if content is not None and content != note.content:
            note.content = content
            updated = True
        if updated:
            note.updated_at = datetime.utcnow()
            success = self.repository.update(note)
            if success:
                return note
            else:
                return None
        return note

    def delete_note(self, note_id: int) -> bool:
        return self.repository.delete(note_id)
