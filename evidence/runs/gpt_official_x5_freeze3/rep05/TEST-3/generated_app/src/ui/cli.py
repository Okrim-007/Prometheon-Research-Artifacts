import sys
from src.persistence.db import Database
from src.business.note_service import NoteService


def main() -> None:
    db = Database()
    service = NoteService(db)

    def print_help() -> None:
        print("Commands:")
        print("  create <title> <content>  - Create a new note")
        print("  list                     - List all notes")
        print("  update <id> <title> <content> - Update a note")
        print("  delete <id>              - Delete a note")
        print("  help                     - Show this help message")
        print("  exit                     - Exit the program")

    print("Welcome to the Note CLI.")
    print_help()

    while True:
        try:
            command_line = input("> ").strip()
        except EOFError:
            print()
            break
        if not command_line:
            continue
        parts = command_line.split(maxsplit=3)
        cmd = parts[0].lower()

        if cmd == "create":
            if len(parts) < 3:
                print("Error: create requires a title and content.")
                continue
            title = parts[1]
            content = parts[2] if len(parts) == 3 else parts[2] + (" " + parts[3] if len(parts) == 4 else "")
            try:
                note = service.create_note(title, content)
                print(f"Note created with ID {note.id}.")
            except ValueError as e:
                print(f"Error: {e}")

        elif cmd == "list":
            notes = service.list_notes()
            if not notes:
                print("No notes found.")
            else:
                for note in notes:
                    print(f"ID: {note.id} | Title: {note.title} | Created: {note.created_at.isoformat()} | Updated: {note.updated_at.isoformat()}")
                    print(f"  Content: {note.content}")

        elif cmd == "update":
            if len(parts) < 4:
                print("Error: update requires id, title and content.")
                continue
            try:
                note_id = int(parts[1])
            except ValueError:
                print("Error: id must be an integer.")
                continue
            title = parts[2]
            content = parts[3]
            try:
                updated_note = service.update_note(note_id, title, content)
                if updated_note:
                    print(f"Note {note_id} updated.")
                else:
                    print(f"Note with ID {note_id} not found.")
            except ValueError as e:
                print(f"Error: {e}")

        elif cmd == "delete":
            if len(parts) < 2:
                print("Error: delete requires id.")
                continue
            try:
                note_id = int(parts[1])
            except ValueError:
                print("Error: id must be an integer.")
                continue
            deleted = service.delete_note(note_id)
            if deleted:
                print(f"Note {note_id} deleted.")
            else:
                print(f"Note with ID {note_id} not found.")

        elif cmd == "help":
            print_help()

        elif cmd == "exit":
            break

        else:
            print(f"Unknown command: {cmd}")

    db.close()


if __name__ == "__main__":
    main()
