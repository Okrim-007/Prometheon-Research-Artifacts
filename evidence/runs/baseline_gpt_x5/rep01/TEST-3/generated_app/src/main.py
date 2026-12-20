import sqlite3
import sys

DB_PATH = 'notes.db'

CREATE_TABLE_SQL = '''
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL
);
'''

INSERT_NOTE_SQL = 'INSERT INTO notes (content) VALUES (?)'
SELECT_ALL_SQL = 'SELECT id, content FROM notes'


def init_db(conn):
    with conn:
        conn.execute(CREATE_TABLE_SQL)


def add_note(conn, content: str):
    with conn:
        conn.execute(INSERT_NOTE_SQL, (content,))


def list_notes(conn):
    cur = conn.execute(SELECT_ALL_SQL)
    return cur.fetchall()


def main():
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    if len(sys.argv) < 2:
        print('Usage: python main.py [add <note> | list]')
        return

    cmd = sys.argv[1].lower()

    if cmd == 'add':
        if len(sys.argv) < 3:
            print('Please provide the note content to add.')
            return
        note_content = ' '.join(sys.argv[2:])
        add_note(conn, note_content)
        print('Note added.')

    elif cmd == 'list':
        notes = list_notes(conn)
        if not notes:
            print('No notes found.')
            return
        for note_id, content in notes:
            print(f'{note_id}: {content}')
    else:
        print('Unknown command. Use "add" or "list".')


if __name__ == '__main__':
    main()
