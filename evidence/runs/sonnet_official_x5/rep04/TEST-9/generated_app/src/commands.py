from pathlib import Path
from typing import List
from src.indexer import index_documents
from src.retriever import generate_answer
from src.database import get_connection, init_db


def index_command(paths: List[str]) -> None:
    """Handle index command."""
    path_objects = [Path(p) for p in paths]
    
    print(f"Indexing {len(path_objects)} path(s)...")
    doc_ids = index_documents(path_objects)
    print(f"Successfully indexed {len(doc_ids)} document(s).")


def query_command(query_text: str) -> None:
    """Handle query command."""
    init_db()
    print(f"Query: {query_text}\n")
    answer = generate_answer(query_text)
    print(answer)


def list_command() -> None:
    """Handle list command."""
    init_db()
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT d.id, d.filename, d.filepath, d.indexed_at, COUNT(c.id) as chunk_count
        FROM documents d
        LEFT JOIN chunks c ON d.id = c.document_id
        GROUP BY d.id
        ORDER BY d.indexed_at DESC
    """)
    
    rows = cursor.fetchall()
    conn.close()
    
    if not rows:
        print("No documents indexed yet.")
        return
    
    print(f"Total documents: {len(rows)}\n")
    print(f"{'ID':<5} {'Filename':<30} {'Chunks':<8} {'Indexed At':<20}")
    print("-" * 70)
    
    for doc_id, filename, filepath, indexed_at, chunk_count in rows:
        filename_display = filename[:27] + '...' if len(filename) > 30 else filename
        indexed_display = indexed_at[:19] if len(indexed_at) > 20 else indexed_at
        print(f"{doc_id:<5} {filename_display:<30} {chunk_count:<8} {indexed_display:<20}")
