import sqlite3
from src.persistence import get_documents, save_index

def build_index() -> None:
    documents = get_documents()
    index_entries = []
    for doc_id, content in documents.items():
        words = set(content.lower().split())
        for word in words:
            index_entries.append((doc_id, 'word', word))
    save_index(index_entries)


def update_index(doc_id: str, content: str) -> None:
    # For simplicity, rebuild entire index
    build_index()
