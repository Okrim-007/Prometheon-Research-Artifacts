import sqlite3
import os
from src.models import NOTE_SCHEMA


DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'notes.db')


def initialize_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(NOTE_SCHEMA)
    conn.commit()
    conn.close()


def get_connection():
    return sqlite3.connect(DB_PATH)
