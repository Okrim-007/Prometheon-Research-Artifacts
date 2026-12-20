import sys
from src.persistence import NoteRepository
from src.business_logic import NoteService


def main() -> None:
    repo = NoteRepository()
    service = NoteService(repo)

    def print_menu() -> None:
        print("\nNote Taking Application")
        print("1. List notes")
        print("2. Create note")
        print("3. View note")
        print("4. Update note")
        print("5. Delete note")
        print("6. Exit")

    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            notes = service.list_notes()
            if not notes:
                print("No notes found.")
            else:
                for note in notes:
                    print(f"ID: {note.id} | Title: {note.title}")

        elif choice == "2":
            title = input("Enter note title: ").strip()
            content = input("Enter note content: ").strip()
            try:
                note = service.create_note(title, content)
                print(f"Note created with ID {note.id}.")
            except Exception as e:
                print(f"Error creating note: {e}")

        elif choice == "3":
            try:
                note_id = int(input("Enter note ID to view: ").strip())
            except ValueError:
                print("Invalid ID.")
                continue
            note = service.get_note(note_id)
            if note:
                print(f"ID: {note.id}\nTitle: {note.title}\nContent: {note.content}")
            else:
                print("Note not found.")

        elif choice == "4":
            try:
                note_id = int(input("Enter note ID to update: ").strip())
            except ValueError:
                print("Invalid ID.")
                continue
            title = input("Enter new title: ").strip()
            content = input("Enter new content: ").strip()
            try:
                success = service.update_note(note_id, title, content)
                if success:
                    print("Note updated successfully.")
                else:
                    print("Note not found or update failed.")
            except Exception as e:
                print(f"Error updating note: {e}")

        elif choice == "5":
            try:
                note_id = int(input("Enter note ID to delete: ").strip())
            except ValueError:
                print("Invalid ID.")
                continue
            success = service.delete_note(note_id)
            if success:
                print("Note deleted successfully.")
            else:
                print("Note not found or delete failed.")

        elif choice == "6":
            print("Exiting application.")
            sys.exit(0)

        else:
            print("Invalid option. Please choose a number between 1 and 6.")


if __name__ == "__main__":
    main()
