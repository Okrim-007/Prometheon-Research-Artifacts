import os
from pathlib import Path
from src.document_processor import process_document
from src.search import search_chunks
from src.models import DocumentModel, QueryModel

def index_command(args):
    """Handle the index command."""
    file_path = args.file
    
    if os.path.isfile(file_path):
        process_document(file_path)
    elif os.path.isdir(file_path):
        supported_extensions = ['.txt', '.md', '.pdf']
        files_indexed = 0
        for root, dirs, files in os.walk(file_path):
            for file in files:
                if Path(file).suffix.lower() in supported_extensions:
                    full_path = os.path.join(root, file)
                    if process_document(full_path):
                        files_indexed += 1
        print(f"\nTotal files indexed: {files_indexed}")
    else:
        print(f"Error: Path not found: {file_path}")

def query_command(args):
    """Handle the query command."""
    query_text = args.query
    top_k = args.top_k if hasattr(args, 'top_k') else 5
    
    results = search_chunks(query_text, top_k=top_k)
    
    QueryModel.create(query_text, len(results))
    
    if not results:
        print("No results found.")
        return
    
    print(f"\nFound {len(results)} results:\n")
    
    for idx, (score, chunk) in enumerate(results, 1):
        chunk_id, doc_id, chunk_index, content, file_path = chunk
        print(f"Result {idx} (score: {score:.4f})")
        print(f"File: {file_path}")
        print(f"Chunk {chunk_index}:")
        preview = content[:300] + '...' if len(content) > 300 else content
        print(preview)
        print("-" * 80)

def list_command(args):
    """Handle the list command."""
    documents = DocumentModel.list_all()
    
    if not documents:
        print("No documents indexed.")
        return
    
    print(f"\nIndexed documents ({len(documents)}):")
    print("-" * 80)
    
    for doc in documents:
        doc_id, file_path, file_hash, file_size, indexed_at = doc
        print(f"ID: {doc_id}")
        print(f"Path: {file_path}")
        print(f"Size: {file_size} bytes")
        print(f"Indexed: {indexed_at}")
        print(f"Hash: {file_hash[:16]}...")
        print("-" * 80)

def remove_command(args):
    """Handle the remove command."""
    doc_id = args.id
    
    documents = DocumentModel.list_all()
    doc = next((d for d in documents if d[0] == doc_id), None)
    
    if not doc:
        print(f"Error: Document with ID {doc_id} not found.")
        return
    
    DocumentModel.delete(doc_id)
    print(f"Removed document: {doc[1]}")
