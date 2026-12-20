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
SELECT_ALL_SQL = 'SELECT id, content FROM notes ORDER BY id'


def init_db(conn):
    with conn:
        conn.execute(CREATE_TABLE_SQL)


def add_note(conn, content: str):
    with conn:
        conn.execute(INSERT_NOTE_SQL, (content,))


def list_notes(conn):
    cursor = conn.execute(SELECT_ALL_SQL)
    return cursor.fetchall()


def main():
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    if len(sys.argv) < 2:
        print("Usage:")
        print("  python main.py add <note content>  - Add a new note")
        print("  python main.py list               - List all notes")
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == 'add':
        if len(sys.argv) < 3:
            print("Error: No note content provided.")
            sys.exit(1)
        note_content = ' '.join(sys.argv[2:])
        add_note(conn, note_content)
        print("Note added.")

    elif command == 'list':
        notes = list_notes(conn)
        if not notes:
            print("No notes found.")
        else:
            for note_id, content in notes:
                print(f"{note_id}: {content}")
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == '__main__':
    main()
