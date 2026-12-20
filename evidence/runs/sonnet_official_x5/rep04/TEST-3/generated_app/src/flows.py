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

def flow_initialize_application():
    init_database()

def flow_create_note():
    title = prompt_for_title()
    if not title:
        display_confirmation("Title cannot be empty. Note creation cancelled.")
        return
    content = prompt_for_content()
    note_id = create_note(title, content)
    display_confirmation(f"Note created successfully with ID: {note_id}")

def flow_list_notes():
    notes = get_all_notes()
    display_notes_list(notes)

def flow_view_note():
    note_id_str = prompt_for_note_id()
    try:
        note_id = int(note_id_str)
    except ValueError:
        display_confirmation("Invalid note ID. Please enter a number.")
        return
    note = get_note_by_id(note_id)
    display_note_details(note)
