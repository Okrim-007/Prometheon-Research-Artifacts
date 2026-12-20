import sqlite3
from typing import List, Tuple

INDEX_DB = 'index.db'


def create_index() -> None:
    """Create the index table in the SQLite database if it does not exist."""
    conn = sqlite3.connect(INDEX_DB)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS index_entries (
            doc_id TEXT NOT NULL,
            word TEXT NOT NULL,
            positions TEXT NOT NULL,
            PRIMARY KEY (doc_id, word)
        )
    ''')
    conn.commit()
    conn.close()


def store_index(doc_id: str, content: str) -> None:
    """Store index entries for a single document.

    Index entries map words to positions in the document.
    Positions are stored as JSON list of integers.
    """
    import json
    conn = sqlite3.connect(INDEX_DB)
    c = conn.cursor()

    # Tokenize content by whitespace and simple normalization
    words = content.lower().split()
    word_positions = {}
    for pos, word in enumerate(words):
        word_positions.setdefault(word, []).append(pos)

    # Insert or replace entries
    for word, positions in word_positions.items():
        positions_json = json.dumps(positions)
        c.execute('''
            INSERT OR REPLACE INTO index_entries (doc_id, word, positions)
            VALUES (?, ?, ?)
        ''', (doc_id, word, positions_json))

    conn.commit()
    conn.close()
