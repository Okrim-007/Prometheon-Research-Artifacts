import os
import datetime
import sqlite3
from typing import List
from src.models import Document
from src.persistence import DatabaseManager

def ingest_documents(directory: str = "data/documents") -> List[Document]:
    os.makedirs(directory, exist_ok=True)
    db = DatabaseManager()
    ingested_docs = []
    for filename in sorted(os.listdir(directory)):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath) and filename.lower().endswith('.txt'):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read().strip()
                if not content:
                    continue
                title = os.path.splitext(filename)[0]
                created_at = datetime.datetime.utcnow()
                doc_id = db.insert_document(title=title, content=content, created_at=created_at)
                doc = Document(id=doc_id, title=title, content=content, created_at=created_at)
                ingested_docs.append(doc)
    db.close()
    return ingested_docs
