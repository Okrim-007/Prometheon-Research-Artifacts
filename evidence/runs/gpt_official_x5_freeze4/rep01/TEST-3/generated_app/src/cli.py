import sys
from src.business_logic import add_note, list_notes, edit_note, remove_note
import src.persistence as persistence
from src.models import Note


def print_note(note: Note) -> None:
    print(f'ID: {note.id}')
    print(f'Title: {note.title}')
    print(f'Content: {note.content}')
    print(f'Created At: {note.created_at}')
    print(f'Updated At: {note.updated_at}')
    print('-' * 40)


def main() -> None:
    persistence.init_db()

    def print_help() -> None:
        print('Commands:')
        print('  add - Add a new note')
        print('  list - List all notes')
        print('  edit <id> - Edit a note by ID')
        print('  delete <id> - Delete a note by ID')
        print('  help - Show this help message')
        print('  exit - Exit the application')

    print('Welcome to the Notes CLI')
    print_help()

    while True:
        try:
            command_line = input('> ').strip()
        except EOFError:
            print()
            break

        if not command_line:
            continue

        parts = command_line.split(maxsplit=1)
        command = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ''

        if command == 'add':
            title = input('Title: ').strip()
            content = input('Content: ').strip()
            try:
                note = add_note(title, content)
                print(f'Note added with ID {note.id}')
            except ValueError as e:
                print(f'Error: {e}')

        elif command == 'list':
            notes = list_notes()
            if not notes:
                print('No notes found.')
            else:
                for note in notes:
                    print_note(note)

        elif command == 'edit':
            if not arg.isdigit():
                print('Error: Please provide a valid note ID to edit.')
                continue
            note_id = int(arg)
            title = input('New Title: ').strip()
            content = input('New Content: ').strip()
            try:
                success = edit_note(note_id, title, content)
                if success:
                    print('Note updated successfully.')
                else:
                    print('Note not found.')
            except ValueError as e:
                print(f'Error: {e}')

        elif command == 'delete':
            if not arg.isdigit():
                print('Error: Please provide a valid note ID to delete.')
                continue
            note_id = int(arg)
            success = remove_note(note_id)
            if success:
                print('Note deleted successfully.')
            else:
                print('Note not found.')

        elif command == 'help':
            print_help()

        elif command == 'exit':
            print('Goodbye!')
            break

        else:
            print('Unknown command. Type "help" for available commands.')

if __name__ == '__main__':
    main()
