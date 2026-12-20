import sys
from src.business_logic import add_note, list_notes, edit_note, remove_note
from src.persistence import initialize_database


def print_menu() -> None:
    print("\nNote Taking Application")
    print("1. Add Note")
    print("2. List Notes")
    print("3. Edit Note")
    print("4. Delete Note")
    print("5. Exit")


def main() -> None:
    initialize_database()
    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            title = input("Enter note title: ").strip()
            content = input("Enter note content: ").strip()
            try:
                note = add_note(title, content)
                print(f"Note added with ID {note.id}")
            except Exception as e:
                print(f"Error adding note: {e}")
        elif choice == "2":
            notes = list_notes()
            if not notes:
                print("No notes found.")
            else:
                for note in notes:
                    print(f"ID: {note.id}")
                    print(f"Title: {note.title}")
                    print(f"Content: {note.content}")
                    print(f"Created At: {note.created_at}")
                    print(f"Updated At: {note.updated_at}")
                    print("-" * 20)
        elif choice == "3":
            try:
                note_id = int(input("Enter note ID to edit: ").strip())
                new_title = input("Enter new title: ").strip()
                new_content = input("Enter new content: ").strip()
                success = edit_note(note_id, new_title, new_content)
                if success:
                    print("Note updated successfully.")
                else:
                    print("Note not found or update failed.")
            except ValueError:
                print("Invalid input. Note ID must be an integer.")
        elif choice == "4":
            try:
                note_id = int(input("Enter note ID to delete: ").strip())
                success = remove_note(note_id)
                if success:
                    print("Note deleted successfully.")
                else:
                    print("Note not found or delete failed.")
            except ValueError:
                print("Invalid input. Note ID must be an integer.")
        elif choice == "5":
            print("Exiting application.")
            sys.exit(0)
        else:
            print("Invalid choice. Please select a valid option.")
