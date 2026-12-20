import sqlite3
import os
from datetime import datetime

DB_PATH = 'notes.db'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_note(title, content):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.now().isoformat()
    cursor.execute(
        'INSERT INTO notes (title, content, created_at, updated_at) VALUES (?, ?, ?, ?)',
        (title, content, now, now)
    )
    conn.commit()
    note_id = cursor.lastrowid
    conn.close()
    return note_id

def list_notes():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, created_at FROM notes ORDER BY updated_at DESC')
    notes = cursor.fetchall()
    conn.close()
    return notes

def view_note(note_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?', (note_id,))
    note = cursor.fetchone()
    conn.close()
    return note

def update_note(note_id, title, content):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.now().isoformat()
    cursor.execute(
        'UPDATE notes SET title = ?, content = ?, updated_at = ? WHERE id = ?',
        (title, content, now, note_id)
    )
    conn.commit()
    conn.close()

def delete_note(note_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM notes WHERE id = ?', (note_id,))
    conn.commit()
    conn.close()

def main():
    init_db()
    
    while True:
        print('\n=== Notes Application ===')
        print('1. Add note')
        print('2. List notes')
        print('3. View note')
        print('4. Update note')
        print('5. Delete note')
        print('6. Exit')
        
        choice = input('\nEnter choice: ').strip()
        
        if choice == '1':
            title = input('Enter title: ').strip()
            content = input('Enter content: ').strip()
            if title and content:
                note_id = add_note(title, content)
                print(f'Note added with ID: {note_id}')
            else:
                print('Title and content cannot be empty')
        
        elif choice == '2':
            notes = list_notes()
            if notes:
                print('\nYour notes:')
                for note in notes:
                    print(f'ID: {note[0]} | Title: {note[1]} | Created: {note[2]}')
            else:
                print('No notes found')
        
        elif choice == '3':
            note_id = input('Enter note ID: ').strip()
            if note_id.isdigit():
                note = view_note(int(note_id))
                if note:
                    print(f'\nID: {note[0]}')
                    print(f'Title: {note[1]}')
                    print(f'Content: {note[2]}')
                    print(f'Created: {note[3]}')
                    print(f'Updated: {note[4]}')
                else:
                    print('Note not found')
            else:
                print('Invalid ID')
        
        elif choice == '4':
            note_id = input('Enter note ID: ').strip()
            if note_id.isdigit():
                note = view_note(int(note_id))
                if note:
                    print(f'Current title: {note[1]}')
                    print(f'Current content: {note[2]}')
                    new_title = input('Enter new title (or press Enter to keep): ').strip()
                    new_content = input('Enter new content (or press Enter to keep): ').strip()
                    title = new_title if new_title else note[1]
                    content = new_content if new_content else note[2]
                    update_note(int(note_id), title, content)
                    print('Note updated')
                else:
                    print('Note not found')
            else:
                print('Invalid ID')
        
        elif choice == '5':
            note_id = input('Enter note ID: ').strip()
            if note_id.isdigit():
                confirm = input(f'Delete note {note_id}? (y/n): ').strip().lower()
                if confirm == 'y':
                    delete_note(int(note_id))
                    print('Note deleted')
            else:
                print('Invalid ID')
        
        elif choice == '6':
            print('Goodbye!')
            break
        
        else:
            print('Invalid choice')

if __name__ == '__main__':
    main()
