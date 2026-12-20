import sys
from src.persistence import NoteRepository
from src.services import NoteService


def main() -> None:
    repo = NoteRepository()
    service = NoteService(repo)

    def print_help() -> None:
        print("""
Note CLI Application

Commands:
  add <title> <content>       Add a new note
  list                        List all notes
  get <id>                   Get note by ID
  update <id> <title> <content> Update note by ID
  delete <id>                Delete note by ID
  help                       Show this help message
  exit                       Exit the application
""")

    print_help()

    while True:
        try:
            command_line = input('> ').strip()
        except EOFError:
            print()
            break

        if not command_line:
            continue

        parts = command_line.split(maxsplit=3)
        cmd = parts[0].lower()

        if cmd == 'add':
            if len(parts) < 3:
                print('Usage: add <title> <content>')
                continue
            title = parts[1]
            content = parts[2] if len(parts) == 3 else parts[2] + (" " + parts[3] if len(parts) == 4 else "")
            note = service.create_note(title, content)
            print(f'Note added with ID {note.id}')

        elif cmd == 'list':
            notes = service.list_notes()
            if not notes:
                print('No notes found.')
            else:
                for note in notes:
                    print(f'ID: {note.id} | Title: {note.title} | Created: {note.created_at.isoformat()}')

        elif cmd == 'get':
            if len(parts) != 2 or not parts[1].isdigit():
                print('Usage: get <id>')
                continue
            note_id = int(parts[1])
            note = service.get_note(note_id)
            if note:
                print(f'ID: {note.id}\nTitle: {note.title}\nContent: {note.content}\nCreated: {note.created_at.isoformat()}\nUpdated: {note.updated_at.isoformat()}')
            else:
                print(f'Note with ID {note_id} not found.')

        elif cmd == 'update':
            if len(parts) < 4 or not parts[1].isdigit():
                print('Usage: update <id> <title> <content>')
                continue
            note_id = int(parts[1])
            title = parts[2]
            content = parts[3]
            success = service.update_note(note_id, title, content)
            if success:
                print(f'Note {note_id} updated.')
            else:
                print(f'Note with ID {note_id} not found.')

        elif cmd == 'delete':
            if len(parts) != 2 or not parts[1].isdigit():
                print('Usage: delete <id>')
                continue
            note_id = int(parts[1])
            success = service.delete_note(note_id)
            if success:
                print(f'Note {note_id} deleted.')
            else:
                print(f'Note with ID {note_id} not found.')

        elif cmd == 'help':
            print_help()

        elif cmd == 'exit':
            break

        else:
            print(f'Unknown command: {cmd}')

if __name__ == '__main__':
    main()
