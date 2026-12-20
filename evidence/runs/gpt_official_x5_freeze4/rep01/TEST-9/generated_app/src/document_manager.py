import os
import sqlite3
from datetime import datetime
from src.models import Document
from src.persistence import Database

class DocumentManager:
    def __init__(self, db: Database, documents_dir: str):
        self.db = db
        self.documents_dir = documents_dir

    def scan_and_load_documents(self):
        """Scan the documents directory, load new or updated documents into the database."""
        for root, _, files in os.walk(self.documents_dir):
            for filename in files:
                if filename.lower().endswith('.txt'):
                    full_path = os.path.join(root, filename)
                    self._load_document(full_path)

    def _load_document(self, path: str):
        last_modified = datetime.fromtimestamp(os.path.getmtime(path))
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()

        with self.db.cursor() as c:
            c.execute('SELECT id, last_modified FROM documents WHERE path = ?', (path,))
            row = c.fetchone()
            if row:
                db_last_modified = row['last_modified']
                if isinstance(db_last_modified, str):
                    db_last_modified = datetime.fromisoformat(db_last_modified)
                if last_modified > db_last_modified:
                    c.execute('UPDATE documents SET content = ?, last_modified = ? WHERE id = ?',
                              (content, last_modified, row['id']))
            else:
                c.execute('INSERT INTO documents (path, content, last_modified) VALUES (?, ?, ?)',
                          (path, content, last_modified))

    def get_all_documents(self):
        with self.db.cursor() as c:
            c.execute('SELECT id, path, content, last_modified FROM documents')
            rows = c.fetchall()
            return [Document(id=row['id'], path=row['path'], content=row['content'], last_modified=row['last_modified']) for row in rows]
