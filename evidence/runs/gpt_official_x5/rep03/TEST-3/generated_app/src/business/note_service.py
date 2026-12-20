from typing import List, Optional
from src.models.note import Note
from src.persistence.db import Database

class NoteService:
    def __init__(self, db_path: str = "notes.db"):
        self.db = Database(db_path)

    def create_note(self, title: str, content: str) -> Note:
        note = Note(id=None, title=title, content=content)
        note_id = self.db.add_note(note)
        note.id = note_id
        return note

    def get_note(self, note_id: int) -> Optional[Note]:
        return self.db.get_note(note_id)

    def list_notes(self) -> List[Note]:
        return self.db.get_all_notes()

    def update_note(self, note_id: int, title: str, content: str) -> bool:
        note = Note(id=note_id, title=title, content=content)
        return self.db.update_note(note)

    def delete_note(self, note_id: int) -> bool:
        return self.db.delete_note(note_id)

    def close(self) -> None:
        self.db.close()
