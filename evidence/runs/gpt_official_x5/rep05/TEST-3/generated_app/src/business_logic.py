from typing import List, Optional
from src.models import Note
from src.persistence import DatabaseManager

class NoteService:
    def __init__(self, db_path: str = "notes.db") -> None:
        self.db = DatabaseManager(db_path)

    def create_note(self, title: str, content: str) -> Note:
        title = title.strip()
        content = content.strip()
        if not title:
            raise ValueError("Title cannot be empty.")
        if not content:
            raise ValueError("Content cannot be empty.")
        note = Note(id=None, title=title, content=content)
        note_id = self.db.add_note(note)
        return Note(id=note_id, title=title, content=content)

    def get_note(self, note_id: int) -> Optional[Note]:
        return self.db.get_note(note_id)

    def list_notes(self) -> List[Note]:
        return self.db.get_all_notes()

    def update_note(self, note_id: int, title: str, content: str) -> bool:
        title = title.strip()
        content = content.strip()
        if not title:
            raise ValueError("Title cannot be empty.")
        if not content:
            raise ValueError("Content cannot be empty.")
        existing_note = self.db.get_note(note_id)
        if existing_note is None:
            return False
        updated_note = Note(id=note_id, title=title, content=content)
        return self.db.update_note(updated_note)

    def delete_note(self, note_id: int) -> bool:
        return self.db.delete_note(note_id)
