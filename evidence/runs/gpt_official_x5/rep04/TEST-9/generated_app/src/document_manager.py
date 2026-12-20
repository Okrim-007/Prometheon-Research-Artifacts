import os
import sqlite3
from typing import List, Optional
from datetime import datetime
from src.models import Document
from src.indexer import Indexer

class DocumentManager:
    def __init__(self, documents_dir: str, db_path: str):
        self.documents_dir = documents_dir
        self.indexer = Indexer(db_path)

    def _get_file_last_modified(self, path: str) -> int:
        return int(os.path.getmtime(path))

    def _load_document(self, path: str, doc_id: int) -> Document:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        last_modified = datetime.fromtimestamp(self._get_file_last_modified(path))
        return Document(id=doc_id, path=path, content=content, last_modified=last_modified)

    def load_all_documents(self) -> List[Document]:
        documents = []
        doc_id = 1
        for root, _, files in os.walk(self.documents_dir):
            for file in sorted(files):
                if file.lower().endswith('.txt'):
                    full_path = os.path.join(root, file)
                    doc = self._load_document(full_path, doc_id)
                    documents.append(doc)
                    doc_id += 1
        return documents

    def index_documents(self) -> None:
        documents = self.load_all_documents()
        for doc in documents:
            last_modified_int = int(doc.last_modified.timestamp())
            self.indexer.add_or_update_document(doc.id, doc.path, doc.content, last_modified_int)

    def get_document_by_id(self, doc_id: int) -> Optional[Document]:
        cur = self.indexer._conn.cursor()
        cur.execute('SELECT path, content, last_modified FROM documents WHERE id = ?', (doc_id,))
        row = cur.fetchone()
        if row:
            path, content, last_modified_int = row
            last_modified = datetime.fromtimestamp(last_modified_int)
            return Document(id=doc_id, path=path, content=content, last_modified=last_modified)
        return None

    def close(self) -> None:
        self.indexer.close()
