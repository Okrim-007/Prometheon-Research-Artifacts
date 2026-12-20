import sys
from src.business_logic import NoteService
from src.persistence import NoteRepository


def main():
    repo = NoteRepository()
    service = NoteService(repo)

    def print_help():
        print("Commands:")
        print("  add <title> <content>       - Add a new note")
        print("  list                       - List all notes")
        print("  get <id>                  - Get note by id")
        print("  update <id> <title> <content> - Update note by id")
        print("  delete <id>               - Delete note by id")
        print("  help                      - Show this help")
        print("  exit                      - Exit the program")

    print("Welcome to the Note CLI application.")
    print_help()

    while True:
        try:
            command_line = input("note> ").strip()
        except EOFError:
            print()
            break
        if not command_line:
            continue
        parts = command_line.split(maxsplit=3)
        cmd = parts[0].lower()

        if cmd == "exit":
            break
        elif cmd == "help":
            print_help()
        elif cmd == "add":
            if len(parts) < 3:
                print("Usage: add <title> <content>")
                continue
            title = parts[1]
            content = parts[2] if len(parts) == 3 else parts[2] + (" " + parts[3] if len(parts) == 4 else "")
            try:
                note = service.create_note(title, content)
                print(f"Note added with id {note.id}")
            except Exception as e:
                print(f"Error adding note: {e}")
        elif cmd == "list":
            notes = service.list_notes()
            if not notes:
                print("No notes found.")
            else:
                for note in notes:
                    print(f"[{note.id}] {note.title} (created: {note.created_at.isoformat()})")
        elif cmd == "get":
            if len(parts) != 2 or not parts[1].isdigit():
                print("Usage: get <id>")
                continue
            note_id = int(parts[1])
            note = service.get_note(note_id)
            if note is None:
                print(f"Note with id {note_id} not found.")
            else:
                print(f"Id: {note.id}")
                print(f"Title: {note.title}")
                print(f"Content: {note.content}")
                print(f"Created at: {note.created_at.isoformat()}")
                print(f"Updated at: {note.updated_at.isoformat()}")
        elif cmd == "update":
            if len(parts) < 4 or not parts[1].isdigit():
                print("Usage: update <id> <title> <content>")
                continue
            note_id = int(parts[1])
            title = parts[2]
            content = parts[3]
            updated_note = service.update_note(note_id, title=title, content=content)
            if updated_note is None:
                print(f"Failed to update note with id {note_id}. It may not exist.")
            else:
                print(f"Note with id {note_id} updated.")
        elif cmd == "delete":
            if len(parts) != 2 or not parts[1].isdigit():
                print("Usage: delete <id>")
                continue
            note_id = int(parts[1])
            success = service.delete_note(note_id)
            if success:
                print(f"Note with id {note_id} deleted.")
            else:
                print(f"Note with id {note_id} not found.")
        else:
            print(f"Unknown command: {cmd}")
            print_help()

if __name__ == "__main__":
    main()
