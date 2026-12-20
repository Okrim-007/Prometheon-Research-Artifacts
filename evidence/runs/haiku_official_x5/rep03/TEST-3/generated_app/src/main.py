import os
from pathlib import Path
from src.database import init_database, close_database
from src.note import create_note, get_all_notes, get_note_by_id, update_note, delete_note
from src.ui import (
    display_menu, prompt_title, prompt_content, prompt_note_selection,
    prompt_confirmation, display_notes, display_note, display_message
)

def get_db_path():
    app_dir = Path.home() / '.notes_app'
    app_dir.mkdir(exist_ok=True)
    return str(app_dir / 'notes.db')

def main():
    db_path = get_db_path()
    db = init_database(db_path)
    
    try:
        while True:
            choice = display_menu()
            
            if choice == '1':
                title = prompt_title()
                content = prompt_content()
                note_id = create_note(db, title, content)
                display_message(f"Note created successfully (ID: {note_id})")
            
            elif choice == '2':
                notes = get_all_notes(db)
                display_notes(notes)
            
            elif choice == '3':
                notes = get_all_notes(db)
                note = prompt_note_selection(notes)
                if note:
                    display_note(note)
            
            elif choice == '4':
                notes = get_all_notes(db)
                note = prompt_note_selection(notes)
                if note:
                    display_note(note)
                    if prompt_confirmation("Edit this note?"):
                        title = prompt_title()
                        content = prompt_content()
                        update_note(db, note.id, title, content)
                        display_message("Note updated successfully")
            
            elif choice == '5':
                notes = get_all_notes(db)
                note = prompt_note_selection(notes)
                if note:
                    display_note(note)
                    if prompt_confirmation("Delete this note?"):
                        delete_note(db, note.id)
                        display_message("Note deleted successfully")
            
            elif choice == '6':
                if prompt_confirmation("Exit application?"):
                    display_message("Goodbye!")
                    break
            
            else:
                display_message("Invalid option. Please try again.")
    
    finally:
        close_database(db)

if __name__ == '__main__':
    main()
