import sys
from datetime import datetime
from src.models import Note
from src.storage import NoteStorage


def main() -> None:
    storage = NoteStorage()
    try:
        while True:
            print("\nNote Taking Application")
            print("1. Add a new note")
            print("2. List all notes")
            print("3. Exit")
            choice = input("Choose an option (1-3): ").strip()

            if choice == "1":
                title = input("Enter note title: ").strip()
                content = input("Enter note content: ").strip()
                try:
                    note = Note(id=None, title=title, content=content, created_at=datetime.now())
                    saved_note = storage.add_note(note)
                    print(f"Note added with ID {saved_note.id}.")
                except Exception as e:
                    print(f"Error adding note: {e}")

            elif choice == "2":
                notes = storage.get_all_notes()
                if not notes:
                    print("No notes found.")
                else:
                    print(f"\n{'ID':<5} {'Title':<20} {'Created At'}")
                    print("-" * 50)
                    for note in notes:
                        created_str = note.created_at.strftime('%Y-%m-%d %H:%M:%S')
                        print(f"{note.id:<5} {note.title:<20} {created_str}")

            elif choice == "3":
                print("Exiting application.")
                break

            else:
                print("Invalid option. Please choose 1, 2, or 3.")
    finally:
        storage.close()


if __name__ == "__main__":
    main()
