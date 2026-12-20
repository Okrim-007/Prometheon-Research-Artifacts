import sqlite3
import os
from pathlib import Path

DB_PATH = Path.home() / '.expense_tracker' / 'expenses.db'

def init_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            FOREIGN KEY (category) REFERENCES categories(name)
        )
    ''')
    
    cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES ('Food')")
    cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES ('Transport')")
    cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES ('Entertainment')")
    cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES ('Utilities')")
    cursor.execute("INSERT OR IGNORE INTO categories (name) VALUES ('Other')")
    
    conn.commit()
    conn.close()

def get_connection():
    return sqlite3.connect(str(DB_PATH))
