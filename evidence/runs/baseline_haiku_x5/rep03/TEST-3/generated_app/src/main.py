import sqlite3
import os
from pathlib import Path
from datetime import datetime

DB_PATH = Path.home() / '.prometheon_notes' / 'notes.db'

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def add_note(title, content):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO notes (title, content) VALUES (?, ?)',
        (title, content)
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

def get_note(note_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, content, created_at, updated_at FROM notes WHERE id = ?', (note_id,))
    note = cursor.fetchone()
    conn.close()
    return note

def update_note(note_id, title, content):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE notes SET title = ?, content = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?',
        (title, content, note_id)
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
        
        choice = input('\nSelect option (1-6): ').strip()
        
        if choice == '1':
            title = input('Note title: ').strip()
            if not title:
                print('Title cannot be empty.')
                continue
            content = input('Note content: ').strip()
            if not content:
                print('Content cannot be empty.')
                continue
            note_id = add_note(title, content)
            print(f'Note added with ID {note_id}')
        
        elif choice == '2':
            notes = list_notes()
            if not notes:
                print('No notes found.')
            else:
                print('\nYour notes:')
                for note_id, title, created_at in notes:
                    print(f'  [{note_id}] {title} (created: {created_at})')
        
        elif choice == '3':
            try:
                note_id = int(input('Enter note ID: ').strip())
                note = get_note(note_id)
                if note:
                    note_id, title, content, created_at, updated_at = note
                    print(f'\nTitle: {title}')
                    print(f'Content: {content}')
                    print(f'Created: {created_at}')
                    print(f'Updated: {updated_at}')
                else:
                    print('Note not found.')
            except ValueError:
                print('Invalid note ID.')
        
        elif choice == '4':
            try:
                note_id = int(input('Enter note ID to update: ').strip())
                note = get_note(note_id)
                if note:
                    title = input('New title (leave blank to keep current): ').strip()
                    content = input('New content (leave blank to keep current): ').strip()
                    if not title:
                        title = note[1]
                    if not content:
                        content = note[2]
                    update_note(note_id, title, content)
                    print('Note updated.')
                else:
                    print('Note not found.')
            except ValueError:
                print('Invalid note ID.')
        
        elif choice == '5':
            try:
                note_id = int(input('Enter note ID to delete: ').strip())
                note = get_note(note_id)
                if note:
                    confirm = input(f'Delete "{note[1]}"? (y/n): ').strip().lower()
                    if confirm == 'y':
                        delete_note(note_id)
                        print('Note deleted.')
                    else:
                        print('Deletion cancelled.')
                else:
                    print('Note not found.')
            except ValueError:
                print('Invalid note ID.')
        
        elif choice == '6':
            print('Goodbye!')
            break
        
        else:
            print('Invalid option. Please select 1-6.')

if __name__ == '__main__':
    main()
