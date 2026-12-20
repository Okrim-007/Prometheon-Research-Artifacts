import sys
from src.business_logic import create_note, retrieve_notes

def main() -> None:
    print("Simple Note Taking Application")
    print("Commands:")
    print("  1 - Create a new note")
    print("  2 - List all notes")
    print("  0 - Exit")

    while True:
        try:
            choice = input("Enter command number: ").strip()
            if choice == '0':
                print("Exiting application.")
                break
            elif choice == '1':
                title = input("Enter note title: ").strip()
                content = input("Enter note content: ").strip()
                if not title:
                    print("Title cannot be empty.")
                    continue
                if not content:
                    print("Content cannot be empty.")
                    continue
                note = create_note(title, content)
                print(f"Note created with ID {note.id} at {note.created_at}")
            elif choice == '2':
                notes = retrieve_notes()
                if not notes:
                    print("No notes found.")
                else:
                    print(f"Found {len(notes)} note(s):")
                    for note in notes:
                        print(f"ID: {note.id}")
                        print(f"Title: {note.title}")
                        print(f"Content: {note.content}")
                        print(f"Created at: {note.created_at}")
                        print("-" * 20)
            else:
                print("Invalid command. Please enter 0, 1, or 2.")
        except KeyboardInterrupt:
            print("\nExiting application.")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == '__main__':
    main()
