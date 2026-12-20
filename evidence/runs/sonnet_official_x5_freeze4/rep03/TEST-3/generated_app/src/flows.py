from src.database import create_note, get_all_notes, get_note_by_id
from src.cli import (
    prompt_for_title,
    prompt_for_content,
    prompt_for_note_id,
    display_notes_list,
    display_note_details,
    confirm_creation
)

def flow_create_note():
    """Execute the create note flow."""
    title = prompt_for_title()
    if not title:
        print("Title cannot be empty.")
        return
    content = prompt_for_content()
    note_id = create_note(title, content)
    confirm_creation(note_id)

def flow_list_notes():
    """Execute the list notes flow."""
    notes = get_all_notes()
    display_notes_list(notes)

def flow_view_note():
    """Execute the view note flow."""
    note_id_str = prompt_for_note_id()
    try:
        note_id = int(note_id_str)
    except ValueError:
        print("Invalid note ID.")
        return
    note = get_note_by_id(note_id)
    display_note_details(note)

def flow_initialize_application():
    """Initialize the application by setting up the database."""
    from src.database import init_database
    init_database()
