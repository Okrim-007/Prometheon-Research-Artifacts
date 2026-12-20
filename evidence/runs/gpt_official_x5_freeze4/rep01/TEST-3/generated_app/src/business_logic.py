from typing import List
from src.models import Note
import src.persistence as persistence


def add_note(title: str, content: str) -> Note:
    if not title.strip():
        raise ValueError('Title cannot be empty')
    if not content.strip():
        raise ValueError('Content cannot be empty')
    return persistence.create_note(title, content)


def list_notes() -> List[Note]:
    return persistence.get_all_notes()


def edit_note(note_id: int, title: str, content: str) -> bool:
    if not title.strip():
        raise ValueError('Title cannot be empty')
    if not content.strip():
        raise ValueError('Content cannot be empty')
    return persistence.update_note(note_id, title, content)


def remove_note(note_id: int) -> bool:
    return persistence.delete_note(note_id)
