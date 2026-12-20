from typing import Optional, List
from datetime import datetime
from src.models.note import Note
from src.persistence.db import Database

class NoteService:
    def __init__(self, db: Database):
        self.db = db
        self.db.connect()

    def create_note(self, title: str, content: str) -> Note:
        if not title.strip():
            raise ValueError("Title cannot be empty.")
        if content is None:
            raise ValueError("Content cannot be None.")
        now = datetime.utcnow()
        note = Note(title=title.strip(), content=content, created_at=now, updated_at=now)
        note_id = self.db.add_note(note)
        note.id = note_id
        return note

    def get_note(self, note_id: int) -> Optional[Note]:
        if note_id <= 0:
            raise ValueError("Note ID must be positive.")
        return self.db.get_note(note_id)

    def update_note(self, note_id: int, title: Optional[str], content: Optional[str]) -> Optional[Note]:
        if note_id <= 0:
            raise ValueError("Note ID must be positive.")
        note = self.db.get_note(note_id)
        if note is None:
            return None
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty.")
            note.title = title.strip()
        if content is not None:
            note.content = content
        note.updated_at = datetime.utcnow()
        updated = self.db.update_note(note)
        if updated:
            return note
        return None

    def delete_note(self, note_id: int) -> bool:
        if note_id <= 0:
            raise ValueError("Note ID must be positive.")
        return self.db.delete_note(note_id)

    def list_notes(self) -> List[Note]:
        return self.db.list_notes()
