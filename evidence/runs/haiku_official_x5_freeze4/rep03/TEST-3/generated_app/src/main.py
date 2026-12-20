from src.database import Database, init_database
from src.note import create_note, get_all_notes, get_note_by_id, update_note, delete_note
from src.ui import (
    display_menu, prompt_title, prompt_content, prompt_selection,
    confirm_action, display_notes, display_note, display_message
)

def main():
    db = Database()
    db.connect()
    init_database(db)
    
    try:
        while True:
            display_menu()
            choice = prompt_selection("Select an option: ")
            
            if choice == 1:
                title = prompt_title()
                content = prompt_content()
                note_id = create_note(db, title, content)
                display_message(f"Note created with ID {note_id}")
            
            elif choice == 2:
                notes = get_all_notes(db)
                display_notes(notes)
            
            elif choice == 3:
                note_id = prompt_selection("Enter note ID: ")
                note = get_note_by_id(db, note_id)
                if note:
                    display_note(note)
                else:
                    display_message("Note not found.")
            
            elif choice == 4:
                note_id = prompt_selection("Enter note ID to update: ")
                note = get_note_by_id(db, note_id)
                if note:
                    display_note(note)
                    title = prompt_title()
                    content = prompt_content()
                    update_note(db, note_id, title, content)
                    display_message("Note updated.")
                else:
                    display_message("Note not found.")
            
            elif choice == 5:
                note_id = prompt_selection("Enter note ID to delete: ")
                note = get_note_by_id(db, note_id)
                if note:
                    display_note(note)
                    if confirm_action("Delete this note?"):
                        delete_note(db, note_id)
                        display_message("Note deleted.")
                    else:
                        display_message("Deletion cancelled.")
                else:
                    display_message("Note not found.")
            
            elif choice == 6:
                display_message("Goodbye!")
                break
            
            else:
                display_message("Invalid option. Please try again.")
    
    finally:
        db.close()

if __name__ == "__main__":
    main()
