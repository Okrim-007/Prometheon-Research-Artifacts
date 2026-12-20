from datetime import datetime
from typing import List
from src.models import Note
from src.persistence import save_note, get_all_notes, initialize_database


def create_note(title: str, content: str) -> Note:
    initialize_database()
    created_at = datetime.utcnow().isoformat() + 'Z'
    note = Note(id=None, title=title, content=content, created_at=created_at)
    saved_note = save_note(note)
    return saved_note


def retrieve_notes() -> List[Note]:
    initialize_database()
    return get_all_notes()
