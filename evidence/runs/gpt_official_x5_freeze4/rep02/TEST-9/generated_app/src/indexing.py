import re
from datetime import datetime
from typing import List
import sqlite3
from src.ingestion import ingest_documents, Document
from src.models import IndexEntry
from src.persistence import DatabaseManager

def tokenize(text: str) -> List[str]:
    # Simple word tokenizer, lowercase
    return re.findall(r'\b\w+\b', text.lower())

def index_documents(directory: str, db_path: str) -> None:
    documents = ingest_documents(directory)
    with DatabaseManager(db_path) as db:
        for doc in documents:
            doc_id = db.insert_document(doc)
            tokens = tokenize(doc.content)
            entries = [IndexEntry(id=0, document_id=doc_id, token=t, position=pos) for pos, t in enumerate(tokens)]
            db.insert_index_entries(entries)
