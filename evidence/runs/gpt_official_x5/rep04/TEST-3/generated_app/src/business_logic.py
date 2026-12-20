from datetime import datetime
from src.models import Note
from src.persistence import create_note, get_all_notes, update_note, delete_note


def add_note(title: str, content: str) -> Note:
    now = datetime.now()
    note = Note(id=None, title=title.strip(), content=content.strip(), created_at=now, updated_at=now)
    return create_note(note)


def list_notes() -> list[Note]:
    return get_all_notes()


def edit_note(note_id: int, new_title: str, new_content: str) -> bool:
    notes = get_all_notes()
    note = next((n for n in notes if n.id == note_id), None)
    if note is None:
        return False
    updated_note = Note(
        id=note.id,
        title=new_title.strip(),
        content=new_content.strip(),
        created_at=note.created_at,
        updated_at=datetime.now(),
    )
    return update_note(updated_note)


def remove_note(note_id: int) -> bool:
    return delete_note(note_id)
