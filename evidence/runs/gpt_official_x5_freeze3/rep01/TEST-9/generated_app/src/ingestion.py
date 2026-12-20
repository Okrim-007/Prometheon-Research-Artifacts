import sqlite3
import os
from datetime import datetime
from src.database import get_db_connection

class Document:
    def __init__(self, id, path, content, created_at):
        self.id = id
        self.path = path
        self.content = content
        self.created_at = created_at


def ingest_documents(directory_path):
    """Load text files from directory_path and store them in the Document entity."""
    conn = get_db_connection()
    c = conn.cursor()

    ingested_docs = []

    for root, _, files in os.walk(directory_path):
        for filename in files:
            if filename.lower().endswith('.txt'):
                full_path = os.path.join(root, filename)
                with open(full_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                created_at = datetime.utcnow().isoformat() + 'Z'

                # Insert or ignore if path already exists
                c.execute('''
                    INSERT OR IGNORE INTO Document (path, content, created_at) VALUES (?, ?, ?)
                ''', (full_path, content, created_at))

                # If inserted, get the id
                c.execute('SELECT id, path, content, created_at FROM Document WHERE path = ?', (full_path,))
                row = c.fetchone()
                doc = Document(row['id'], row['path'], row['content'], row['created_at'])
                ingested_docs.append(doc)

    conn.commit()
    conn.close()

    return ingested_docs
