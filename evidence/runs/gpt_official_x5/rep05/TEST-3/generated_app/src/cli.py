import sys
from src.business_logic import NoteService

def print_help() -> None:
    print("""
Note CLI Application

Commands:
  create <title> <content>    Create a new note
  get <id>                   Get a note by ID
  list                       List all notes
  update <id> <title> <content>  Update a note by ID
  delete <id>                Delete a note by ID
  help                       Show this help message
""")

def main() -> None:
    service = NoteService()
    args = sys.argv[1:]

    if not args or args[0] == "help":
        print_help()
        return

    command = args[0].lower()

    try:
        if command == "create":
            if len(args) < 3:
                print("Error: create requires <title> and <content>")
                return
            title = args[1]
            content = " ".join(args[2:])
            note = service.create_note(title, content)
            print(f"Note created with ID {note.id}")

        elif command == "get":
            if len(args) != 2:
                print("Error: get requires <id>")
                return
            note_id = int(args[1])
            note = service.get_note(note_id)
            if note:
                print(f"ID: {note.id}\nTitle: {note.title}\nContent: {note.content}")
            else:
                print(f"Note with ID {note_id} not found.")

        elif command == "list":
            notes = service.list_notes()
            if not notes:
                print("No notes found.")
                return
            for note in notes:
                print(f"ID: {note.id} | Title: {note.title}")

        elif command == "update":
            if len(args) < 4:
                print("Error: update requires <id> <title> <content>")
                return
            note_id = int(args[1])
            title = args[2]
            content = " ".join(args[3:])
            success = service.update_note(note_id, title, content)
            if success:
                print(f"Note {note_id} updated.")
            else:
                print(f"Note with ID {note_id} not found.")

        elif command == "delete":
            if len(args) != 2:
                print("Error: delete requires <id>")
                return
            note_id = int(args[1])
            success = service.delete_note(note_id)
            if success:
                print(f"Note {note_id} deleted.")
            else:
                print(f"Note with ID {note_id} not found.")

        else:
            print(f"Unknown command: {command}")
            print_help()

    except ValueError as ve:
        print(f"Error: {ve}")

if __name__ == "__main__":
    main()
