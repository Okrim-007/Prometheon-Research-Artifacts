from src.database import Database
from src.models import create_note, get_all_notes, get_note_by_id, update_note, delete_note
from src.ui import (
    display_main_menu, display_notes_list, prompt_note_input,
    prompt_selection, display_note, confirm_action, display_message
)

class Application:
    def __init__(self, db):
        self.db = db
        self.running = True

    def run(self):
        while self.running:
            display_main_menu()
            choice = input("Select an option (1-6): ").strip()
            
            if choice == '1':
                self.view_all_notes()
            elif choice == '2':
                self.create_new_note()
            elif choice == '3':
                self.view_note_details()
            elif choice == '4':
                self.edit_note()
            elif choice == '5':
                self.delete_note()
            elif choice == '6':
                self.exit_app()
            else:
                display_message("Invalid option. Please try again.")

    def view_all_notes(self):
        notes = get_all_notes(self.db)
        display_notes_list(notes)

    def create_new_note(self):
        result = prompt_note_input(editing=False)
        if result:
            title, content = result
            note_id = create_note(self.db, title, content)
            display_message(f"Note created successfully (ID: {note_id})")

    def view_note_details(self):
        notes = get_all_notes(self.db)
        if not notes:
            display_message("No notes to view.")
            return
        display_notes_list(notes)
        choice = prompt_selection("Enter note number to view: ", len(notes))
        note = notes[choice - 1]
        display_note(note)

    def edit_note(self):
        notes = get_all_notes(self.db)
        if not notes:
            display_message("No notes to edit.")
            return
        display_notes_list(notes)
        choice = prompt_selection("Enter note number to edit: ", len(notes))
        note = notes[choice - 1]
        display_note(note)
        if confirm_action("Edit this note?"):
            result = prompt_note_input(editing=True)
            if result:
                title, content = result
                if update_note(self.db, note.id, title, content):
                    display_message("Note updated successfully.")
                else:
                    display_message("Failed to update note.")

    def delete_note(self):
        notes = get_all_notes(self.db)
        if not notes:
            display_message("No notes to delete.")
            return
        display_notes_list(notes)
        choice = prompt_selection("Enter note number to delete: ", len(notes))
        note = notes[choice - 1]
        display_note(note)
        if confirm_action("Delete this note?"):
            if delete_note(self.db, note.id):
                display_message("Note deleted successfully.")
            else:
                display_message("Failed to delete note.")

    def exit_app(self):
        if confirm_action("Exit application?"):
            self.running = False
            self.db.close()
            display_message("Goodbye!")
