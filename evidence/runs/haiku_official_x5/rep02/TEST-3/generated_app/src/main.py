import sys
from src.database import init_database
from src.ui import display_menu, display_message
from src.note_store import create_note, list_notes, get_note, update_note, delete_note

def main():
    init_database()
    
    while True:
        choice = display_menu()
        
        if choice == '1':
            from src.ui import prompt_title, prompt_content
            title = prompt_title()
            content = prompt_content()
            note_id = create_note(title, content)
            display_message(f"Note created with ID: {note_id}")
        
        elif choice == '2':
            notes = list_notes()
            if notes:
                from src.ui import display_notes
                display_notes(notes)
            else:
                display_message("No notes found.")
        
        elif choice == '3':
            from src.ui import prompt_note_id, display_note
            note_id = prompt_note_id()
            note = get_note(note_id)
            if note:
                display_note(note)
            else:
                display_message("Note not found.")
        
        elif choice == '4':
            from src.ui import prompt_note_id, prompt_title, prompt_content
            note_id = prompt_note_id()
            note = get_note(note_id)
            if note:
                title = prompt_title()
                content = prompt_content()
                update_note(note_id, title, content)
                display_message("Note updated.")
            else:
                display_message("Note not found.")
        
        elif choice == '5':
            from src.ui import prompt_note_id, prompt_confirmation
            note_id = prompt_note_id()
            note = get_note(note_id)
            if note:
                if prompt_confirmation("Are you sure you want to delete this note?"):
                    delete_note(note_id)
                    display_message("Note deleted.")
                else:
                    display_message("Deletion cancelled.")
            else:
                display_message("Note not found.")
        
        elif choice == '6':
            display_message("Goodbye!")
            sys.exit(0)
        
        else:
            display_message("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
