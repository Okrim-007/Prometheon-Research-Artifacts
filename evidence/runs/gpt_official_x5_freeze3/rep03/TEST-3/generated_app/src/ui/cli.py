import sys
from src.persistence.db import Database
from src.business.note_service import NoteService


def print_help() -> None:
    print("""
Note Management CLI

Commands:
  add <title> <content>       Add a new note
  list                        List all notes
  get <id>                   Get note by ID
  update <id> <title> <content>  Update note by ID
  delete <id>                Delete note by ID
  help                       Show this help message
  exit                       Exit the application
""")


def main() -> None:
    db = Database()
    service = NoteService(db)

    print("Welcome to Note Management CLI. Type 'help' for commands.")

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

        try:
            if cmd == "add":
                if len(parts) < 3:
                    print("Usage: add <title> <content>")
                    continue
                title = parts[1]
                content = parts[2] if len(parts) == 3 else parts[2] + (" " + parts[3] if len(parts) == 4 else "")
                note = service.create_note(title, content)
                print(f"Note added with ID {note.id}.")

            elif cmd == "list":
                notes = service.list_notes()
                if not notes:
                    print("No notes found.")
                else:
                    for note in notes:
                        print(f"ID: {note.id} | Title: {note.title} | Updated: {note.updated_at.isoformat()}")

            elif cmd == "get":
                if len(parts) != 2 or not parts[1].isdigit():
                    print("Usage: get <id>")
                    continue
                note_id = int(parts[1])
                note = service.get_note(note_id)
                if note is None:
                    print(f"Note with ID {note_id} not found.")
                else:
                    print(f"ID: {note.id}\nTitle: {note.title}\nContent: {note.content}\nCreated: {note.created_at.isoformat()}\nUpdated: {note.updated_at.isoformat()}")

            elif cmd == "update":
                if len(parts) < 4 or not parts[1].isdigit():
                    print("Usage: update <id> <title> <content>")
                    continue
                note_id = int(parts[1])
                title = parts[2]
                content = parts[3]
                updated_note = service.update_note(note_id, title, content)
                if updated_note is None:
                    print(f"Note with ID {note_id} not found or not updated.")
                else:
                    print(f"Note with ID {note_id} updated.")

            elif cmd == "delete":
                if len(parts) != 2 or not parts[1].isdigit():
                    print("Usage: delete <id>")
                    continue
                note_id = int(parts[1])
                deleted = service.delete_note(note_id)
                if deleted:
                    print(f"Note with ID {note_id} deleted.")
                else:
                    print(f"Note with ID {note_id} not found.")

            elif cmd == "help":
                print_help()

            elif cmd == "exit":
                break

            else:
                print(f"Unknown command: {cmd}. Type 'help' for commands.")

        except Exception as e:
            print(f"Error: {e}")

    db.close()
    print("Goodbye!")

if __name__ == "__main__":
    main()
