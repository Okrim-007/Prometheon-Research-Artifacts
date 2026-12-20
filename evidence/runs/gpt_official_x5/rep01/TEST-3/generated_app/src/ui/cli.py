import sys
from typing import Optional
from src.persistence.db import Database
from src.business.note_service import NoteService


def print_note(note) -> None:
    print(f"ID: {note.id}")
    print(f"Title: {note.title}")
    print(f"Content: {note.content}")
    print(f"Created At: {note.created_at}")
    print(f"Updated At: {note.updated_at}")
    print("-" * 40)


def main() -> None:
    db = Database()
    service = NoteService(db)

    def help_text():
        print("Commands:")
        print("  add <title> <content> - Add a new note")
        print("  list - List all notes")
        print("  get <id> - Get note by ID")
        print("  update <id> [title] [content] - Update note")
        print("  delete <id> - Delete note by ID")
        print("  exit - Exit the program")

    help_text()

    while True:
        try:
            command_line = input("> ").strip()
            if not command_line:
                continue
            parts = command_line.split(maxsplit=3)
            cmd = parts[0].lower()

            if cmd == "exit":
                break

            elif cmd == "add":
                if len(parts) < 3:
                    print("Usage: add <title> <content>")
                    continue
                title = parts[1]
                content = parts[2] if len(parts) == 3 else parts[2] + (" " + parts[3] if len(parts) == 4 else "")
                note = service.create_note(title, content)
                print(f"Note added with ID {note.id}")

            elif cmd == "list":
                notes = service.list_notes()
                if not notes:
                    print("No notes found.")
                for note in notes:
                    print_note(note)

            elif cmd == "get":
                if len(parts) != 2 or not parts[1].isdigit():
                    print("Usage: get <id>")
                    continue
                note_id = int(parts[1])
                note = service.get_note(note_id)
                if note:
                    print_note(note)
                else:
                    print(f"Note with ID {note_id} not found.")

            elif cmd == "update":
                if len(parts) < 2 or not parts[1].isdigit():
                    print("Usage: update <id> [title] [content]")
                    continue
                note_id = int(parts[1])
                title: Optional[str] = None
                content: Optional[str] = None
                if len(parts) >= 3:
                    title = parts[2]
                if len(parts) == 4:
                    content = parts[3]
                updated_note = service.update_note(note_id, title, content)
                if updated_note:
                    print(f"Note with ID {note_id} updated.")
                else:
                    print(f"Note with ID {note_id} not found or not updated.")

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

            else:
                print(f"Unknown command: {cmd}")
                help_text()

        except Exception as e:
            print(f"Error: {e}")

    db.close()

if __name__ == "__main__":
    main()
