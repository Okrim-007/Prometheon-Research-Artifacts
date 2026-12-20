import os
import sqlite3
import json
from typing import List, Tuple, Dict

DOCUMENTS_DIR = 'documents'
INDEX_DB = 'index.db'
LOG_DB = 'query_log.db'


def save_document(doc_id: str, content: str, metadata: Dict) -> None:
    """Save document content to a text file and metadata to a JSON file."""
    if not os.path.exists(DOCUMENTS_DIR):
        os.makedirs(DOCUMENTS_DIR)
    file_path = os.path.join(DOCUMENTS_DIR, f'{doc_id}.txt')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    meta_path = os.path.join(DOCUMENTS_DIR, f'{doc_id}.json')
    with open(meta_path, 'w', encoding='utf-8') as f:
        json.dump(metadata, f)


def load_documents() -> List[Tuple[str, str, Dict]]:
    """Load all documents and their metadata from the documents directory."""
    docs = []
    if not os.path.exists(DOCUMENTS_DIR):
        return docs
    for filename in os.listdir(DOCUMENTS_DIR):
        if filename.endswith('.txt'):
            doc_id = filename[:-4]
            file_path = os.path.join(DOCUMENTS_DIR, filename)
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            meta_path = os.path.join(DOCUMENTS_DIR, f'{doc_id}.json')
            metadata = {}
            if os.path.exists(meta_path):
                with open(meta_path, 'r', encoding='utf-8') as f:
                    metadata = json.load(f)
            docs.append((doc_id, content, metadata))
    return docs


def save_index() -> None:
    """Placeholder for saving index if needed. Index is stored in SQLite."""
    pass


def load_index() -> None:
    """Placeholder for loading index if needed. Index is stored in SQLite."""
    pass


def log_query_response(query: str, response: str) -> None:
    """Log the user query and system response to a SQLite database."""
    conn = sqlite3.connect(LOG_DB)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS query_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT NOT NULL,
            response TEXT NOT NULL
        )
    ''')
    c.execute('INSERT INTO query_log (query, response) VALUES (?, ?)', (query, response))
    conn.commit()
    conn.close()
