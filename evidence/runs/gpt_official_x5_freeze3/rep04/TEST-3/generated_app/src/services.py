from datetime import datetime
from typing import Optional, List
from src.models import Note
from src.storage import StorageManager

class NoteService:
    def __init__(self, storage: Optional[StorageManager] = None):
        self.storage = storage or StorageManager()

    def create_note(self, title: str, content: str) -> Note:
        note = Note(title=title.strip(), content=content.strip())
        note_id = self.storage.add_note(note)
        note.id = note_id
        return note

    def get_note(self, note_id: int) -> Optional[Note]:
        return self.storage.get_note(note_id)

    def update_note(self, note_id: int, title: Optional[str] = None, content: Optional[str] = None) -> Optional[Note]:
        note = self.storage.get_note(note_id)
        if note is None:
            return None
        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Title cannot be empty.")
            note.title = title
        if content is not None:
            note.content = content.strip()
        note.updated_at = datetime.utcnow()
        updated = self.storage.update_note(note)
        if updated:
            return note
        return None

    def delete_note(self, note_id: int) -> bool:
        return self.storage.delete_note(note_id)

    def list_notes(self) -> List[Note]:
        return self.storage.list_notes()
