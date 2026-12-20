import sys
from src.database import Database, init_database, close_database
from src.note import create_note, get_all_notes, get_note_by_id, update_note, delete_note
from src.ui import display_menu, prompt_title, prompt_content, prompt_note_selection, prompt_confirmation, display_notes, display_note, display_message

def main():
    db = init_database()
    
    try:
        while True:
            choice = display_menu()
            
            if choice == '1':
                title = prompt_title()
                content = prompt_content()
                create_note(db, title, content)
                display_message('Note created successfully.')
            
            elif choice == '2':
                notes = get_all_notes(db)
                if notes:
                    display_notes(notes)
                else:
                    display_message('No notes found.')
            
            elif choice == '3':
                notes = get_all_notes(db)
                if notes:
                    display_notes(notes)
                    note_id = prompt_note_selection(len(notes))
                    note = get_note_by_id(db, note_id)
                    if note:
                        display_note(note)
                else:
                    display_message('No notes found.')
            
            elif choice == '4':
                notes = get_all_notes(db)
                if notes:
                    display_notes(notes)
                    note_id = prompt_note_selection(len(notes))
                    title = prompt_title()
                    content = prompt_content()
                    update_note(db, note_id, title, content)
                    display_message('Note updated successfully.')
                else:
                    display_message('No notes found.')
            
            elif choice == '5':
                notes = get_all_notes(db)
                if notes:
                    display_notes(notes)
                    note_id = prompt_note_selection(len(notes))
                    if prompt_confirmation('Delete this note?'):
                        delete_note(db, note_id)
                        display_message('Note deleted successfully.')
                else:
                    display_message('No notes found.')
            
            elif choice == '6':
                display_message('Goodbye!')
                break
            
            else:
                display_message('Invalid choice. Please try again.')
    
    finally:
        close_database(db)

if __name__ == '__main__':
    main()
