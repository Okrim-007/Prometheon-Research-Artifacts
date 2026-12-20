import sys
from src.database import init_database, close_database
from src.note import create_note, list_notes, get_note, update_note, delete_note
from src.ui import display_menu, prompt_title, prompt_content, prompt_note_id, prompt_confirmation, display_notes, display_note, display_message

def main():
    db = init_database()
    
    try:
        while True:
            choice = display_menu()
            
            if choice == '1':
                title = prompt_title()
                content = prompt_content()
                note = create_note(db, title, content)
                display_message(f"Note created with ID {note['id']}")
            
            elif choice == '2':
                notes = list_notes(db)
                if notes:
                    display_notes(notes)
                else:
                    display_message("No notes found.")
            
            elif choice == '3':
                notes = list_notes(db)
                if notes:
                    display_notes(notes)
                    note_id = prompt_note_id()
                    note = get_note(db, note_id)
                    if note:
                        display_note(note)
                    else:
                        display_message("Note not found.")
                else:
                    display_message("No notes found.")
            
            elif choice == '4':
                notes = list_notes(db)
                if notes:
                    display_notes(notes)
                    note_id = prompt_note_id()
                    note = get_note(db, note_id)
                    if note:
                        title = prompt_title()
                        content = prompt_content()
                        update_note(db, note_id, title, content)
                        display_message("Note updated.")
                    else:
                        display_message("Note not found.")
                else:
                    display_message("No notes found.")
            
            elif choice == '5':
                notes = list_notes(db)
                if notes:
                    display_notes(notes)
                    note_id = prompt_note_id()
                    note = get_note(db, note_id)
                    if note:
                        if prompt_confirmation("Are you sure you want to delete this note?"):
                            delete_note(db, note_id)
                            display_message("Note deleted.")
                        else:
                            display_message("Deletion cancelled.")
                    else:
                        display_message("Note not found.")
                else:
                    display_message("No notes found.")
            
            elif choice == '6':
                display_message("Goodbye!")
                break
            
            else:
                display_message("Invalid choice. Please try again.")
    
    finally:
        close_database(db)

if __name__ == "__main__":
    main()
