from datetime import datetime
from typing import List, Optional
from src.models.note import Note
from src.persistence.db import Database

class NoteService:
    def __init__(self, db: Database):
        self.db = db

    def create_note(self, title: str, content: str) -> Note:
        title = title.strip()
        content = content.strip()
        if not title:
            raise ValueError("Title cannot be empty.")
        now = datetime.utcnow()
        note = Note(id=None, title=title, content=content, created_at=now, updated_at=now)
        note_id = self.db.insert_note(note)
        note.id = note_id
        return note

    def get_note(self, note_id: int) -> Optional[Note]:
        return self.db.get_note_by_id(note_id)

    def list_notes(self) -> List[Note]:
        return self.db.get_all_notes()

    def update_note(self, note_id: int, title: str, content: str) -> Optional[Note]:
        existing = self.db.get_note_by_id(note_id)
        if not existing:
            return None
        title = title.strip()
        content = content.strip()
        if not title:
            raise ValueError("Title cannot be empty.")
        existing.title = title
        existing.content = content
        existing.updated_at = datetime.utcnow()
        updated = self.db.update_note(existing)
        if updated:
            return existing
        return None

    def delete_note(self, note_id: int) -> bool:
        return self.db.delete_note(note_id)
