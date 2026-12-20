import sqlite3
from typing import List
from src.models import Note

DB_PATH = 'notes.db'


def initialize_database() -> None:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        conn.commit()
    finally:
        conn.close()


def save_note(note: Note) -> Note:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO notes (title, content, created_at) VALUES (?, ?, ?)',
            (note.title, note.content, note.created_at)
        )
        conn.commit()
        note_id = cursor.lastrowid
        return Note(id=note_id, title=note.title, content=note.content, created_at=note.created_at)
    finally:
        conn.close()


def get_all_notes() -> List[Note]:
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('SELECT id, title, content, created_at FROM notes ORDER BY created_at DESC')
        rows = cursor.fetchall()
        notes = [Note(id=row[0], title=row[1], content=row[2], created_at=row[3]) for row in rows]
        return notes
    finally:
        conn.close()
