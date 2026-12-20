from src.database import init_database, create_note, get_all_notes, get_note_by_id
from src.ui import (
    display_menu,
    prompt_for_title,
    prompt_for_content,
    prompt_for_note_id,
    display_notes_list,
    display_note_details,
    display_confirmation
)

def flow_initialize_application() -> None:
    """Initialize the application by setting up the database."""
    init_database()

def flow_create_note() -> None:
    """Flow for creating a new note."""
    title = prompt_for_title()
    if not title:
        display_confirmation("Note title cannot be empty. Note not created.")
        return
    content = prompt_for_content()
    note_id = create_note(title, content)
    display_confirmation(f"Note created successfully with ID: {note_id}")

def flow_list_notes() -> None:
    """Flow for listing all notes."""
    notes = get_all_notes()
    display_notes_list(notes)

def flow_view_note() -> None:
    """Flow for viewing a specific note by ID."""
    note_id = prompt_for_note_id()
    if note_id is None:
        return
    note = get_note_by_id(note_id)
    if note is None:
        display_confirmation(f"No note found with ID: {note_id}")
    else:
        display_note_details(note)
