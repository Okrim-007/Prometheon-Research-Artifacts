import sqlite3
import sys

DB_PATH = 'notes.db'

CREATE_TABLE_SQL = '''
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL
);
'''

INSERT_NOTE_SQL = 'INSERT INTO notes (content) VALUES (?);'
SELECT_ALL_SQL = 'SELECT id, content FROM notes ORDER BY id;'
DELETE_NOTE_SQL = 'DELETE FROM notes WHERE id = ?;'


def init_db(conn):
    with conn:
        conn.execute(CREATE_TABLE_SQL)


def add_note(conn, content: str):
    with conn:
        conn.execute(INSERT_NOTE_SQL, (content,))


def list_notes(conn):
    cur = conn.execute(SELECT_ALL_SQL)
    return cur.fetchall()


def delete_note(conn, note_id: int):
    with conn:
        conn.execute(DELETE_NOTE_SQL, (note_id,))


def print_notes(notes):
    if not notes:
        print('No notes found.')
        return
    for note_id, content in notes:
        print(f'{note_id}: {content}')


def main():
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    print('Simple Notes Application')
    print('Commands: add <note>, list, delete <id>, exit')

    while True:
        try:
            command = input('> ').strip()
        except EOFError:
            print()
            break

        if not command:
            continue

        parts = command.split(maxsplit=1)
        cmd = parts[0].lower()

        if cmd == 'add':
            if len(parts) < 2 or not parts[1].strip():
                print('Usage: add <note>')
                continue
            add_note(conn, parts[1].strip())
            print('Note added.')

        elif cmd == 'list':
            notes = list_notes(conn)
            print_notes(notes)

        elif cmd == 'delete':
            if len(parts) < 2 or not parts[1].isdigit():
                print('Usage: delete <id>')
                continue
            note_id = int(parts[1])
            delete_note(conn, note_id)
            print(f'Note {note_id} deleted if it existed.')

        elif cmd == 'exit':
            break

        else:
            print('Unknown command. Available commands: add, list, delete, exit')

    conn.close()


if __name__ == '__main__':
    main()
