import os
from typing import List
from src.document_processor import process_document
from src.search import search_chunks
from src.models import DocumentModel

def index_command(filepath: str) -> None:
    """Index a document."""
    try:
        # Resolve to absolute path
        abs_path = os.path.abspath(filepath)
        
        # Check if already indexed
        existing = DocumentModel.get_by_filepath(abs_path)
        if existing:
            print(f'Document already indexed: {abs_path}')
            return
        
        # Process document
        doc_id, num_chunks = process_document(abs_path)
        print(f'Indexed document {abs_path}')
        print(f'  Document ID: {doc_id}')
        print(f'  Chunks created: {num_chunks}')
    except FileNotFoundError as e:
        print(f'Error: {e}')
    except ValueError as e:
        print(f'Error: {e}')
    except Exception as e:
        print(f'Unexpected error: {e}')

def query_command(query_text: str, limit: int = 5) -> None:
    """Query indexed documents."""
    try:
        results = search_chunks(query_text, limit=limit)
        
        if not results:
            print('No results found.')
            return
        
        print(f'Found {len(results)} results:\n')
        for i, result in enumerate(results, 1):
            print(f'Result {i} (score: {result["score"]:.4f})')
            print(f'  File: {result["filepath"]}')
            print(f'  Chunk {result["chunk_index"]}: {result["content"][:200]}...')
            print()
    except Exception as e:
        print(f'Error during query: {e}')

def list_command() -> None:
    """List all indexed documents."""
    try:
        documents = DocumentModel.list_all()
        
        if not documents:
            print('No documents indexed.')
            return
        
        print(f'Indexed documents ({len(documents)}):\n')
        for doc in documents:
            print(f'ID {doc["id"]}: {doc["filepath"]}')
            print(f'  Indexed: {doc["indexed_at"]}')
            print(f'  Hash: {doc["content_hash"][:16]}...')
            print()
    except Exception as e:
        print(f'Error listing documents: {e}')

def remove_command(doc_id: int) -> None:
    """Remove a document from the index."""
    try:
        # Check if exists
        conn = DocumentModel.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT filepath FROM documents WHERE id = ?', (doc_id,))
        row = cursor.fetchone()
        conn.close()
        
        if not row:
            print(f'Document ID {doc_id} not found.')
            return
        
        filepath = row['filepath']
        DocumentModel.delete(doc_id)
        print(f'Removed document ID {doc_id}: {filepath}')
    except Exception as e:
        print(f'Error removing document: {e}')
