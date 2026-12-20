from typing import List, Optional
from src.models import Note
from src.persistence import NoteRepository

class NoteService:
    def __init__(self, repository: NoteRepository):
        self.repository = repository

    def create_note(self, title: str, content: str) -> Note:
        if not title.strip():
            raise ValueError("Title cannot be empty.")
        if content is None:
            raise ValueError("Content cannot be None.")
        note = Note(id=None, title=title.strip(), content=content)
        return self.repository.add(note)

    def get_note(self, note_id: int) -> Optional[Note]:
        if note_id <= 0:
            raise ValueError("Note ID must be positive.")
        return self.repository.get(note_id)

    def list_notes(self) -> List[Note]:
        return self.repository.list_all()

    def update_note(self, note_id: int, title: str, content: str) -> bool:
        if note_id <= 0:
            raise ValueError("Note ID must be positive.")
        if not title.strip():
            raise ValueError("Title cannot be empty.")
        if content is None:
            raise ValueError("Content cannot be None.")
        note = Note(id=note_id, title=title.strip(), content=content)
        return self.repository.update(note)

    def delete_note(self, note_id: int) -> bool:
        if note_id <= 0:
            raise ValueError("Note ID must be positive.")
        return self.repository.delete(note_id)
