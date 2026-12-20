import sys
from src.business_logic import NoteService
from src.persistence import NoteRepository


def main() -> None:
    repository = NoteRepository()
    service = NoteService(repository)

    def print_menu() -> None:
        print("\nNote Taking Application")
        print("1. Create note")
        print("2. List notes")
        print("3. View note")
        print("4. Update note")
        print("5. Delete note")
        print("6. Exit")

    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            title = input("Enter note title: ").strip()
            content = input("Enter note content: ").strip()
            try:
                note = service.create_note(title, content)
                print(f"Note created with ID {note.id}.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            notes = service.list_notes()
            if not notes:
                print("No notes found.")
            else:
                for note in notes:
                    print(f"ID: {note.id} | Title: {note.title}")

        elif choice == "3":
            try:
                note_id = int(input("Enter note ID to view: ").strip())
                note = service.get_note(note_id)
                if note:
                    print(f"ID: {note.id}\nTitle: {note.title}\nContent: {note.content}")
                else:
                    print("Note not found.")
            except ValueError:
                print("Invalid ID.")

        elif choice == "4":
            try:
                note_id = int(input("Enter note ID to update: ").strip())
                title = input("Enter new title: ").strip()
                content = input("Enter new content: ").strip()
                updated = service.update_note(note_id, title, content)
                if updated:
                    print("Note updated successfully.")
                else:
                    print("Note not found or not updated.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "5":
            try:
                note_id = int(input("Enter note ID to delete: ").strip())
                deleted = service.delete_note(note_id)
                if deleted:
                    print("Note deleted successfully.")
                else:
                    print("Note not found or not deleted.")
            except ValueError:
                print("Invalid ID.")

        elif choice == "6":
            print("Exiting application.")
            break

        else:
            print("Invalid option. Please choose a number between 1 and 6.")


if __name__ == "__main__":
    main()
