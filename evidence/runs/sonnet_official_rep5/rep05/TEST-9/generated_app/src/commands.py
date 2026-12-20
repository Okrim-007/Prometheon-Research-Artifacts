import os
from src.indexer import index_file, index_directory
from src.query_engine import search_documents, format_results
from src.models import DocumentModel, DocumentChunkModel
from src.database import init_database

def index_command(path: str, recursive: bool = False) -> str:
    """Handle index command."""
    init_database()
    
    if not os.path.exists(path):
        return f"Error: Path does not exist: {path}"
    
    if os.path.isfile(path):
        success, message = index_file(path)
        return message
    elif os.path.isdir(path):
        results = index_directory(path, recursive)
        success_count = sum(1 for success, _ in results if success)
        total_count = len(results)
        
        output_lines = [f"Indexed {success_count}/{total_count} files"]
        for success, message in results:
            if not success:
                output_lines.append(f"  {message}")
        
        return '\n'.join(output_lines)
    else:
        return f"Error: Invalid path: {path}"

def query_command(query: str, top_k: int = 10) -> str:
    """Handle query command."""
    init_database()
    
    if not query.strip():
        return "Error: Query cannot be empty"
    
    results = search_documents(query, top_k)
    return format_results(results)

def list_command() -> str:
    """Handle list command."""
    init_database()
    
    documents = DocumentModel.get_all()
    
    if not documents:
        return "No documents indexed."
    
    output_lines = [f"Total documents: {len(documents)}\n"]
    
    for doc in documents:
        output_lines.append(f"ID: {doc['id']}")
        output_lines.append(f"  Path: {doc['file_path']}")
        output_lines.append(f"  Size: {doc['file_size']} bytes")
        output_lines.append(f"  Indexed: {doc['indexed_at']}")
        output_lines.append("")
    
    return '\n'.join(output_lines)

def remove_command(path: str) -> str:
    """Handle remove command."""
    init_database()
    
    path = os.path.abspath(path)
    doc = DocumentModel.get_by_path(path)
    
    if not doc:
        return f"Document not found: {path}"
    
    DocumentModel.delete_by_path(path)
    return f"Removed document: {path}"

def clear_command() -> str:
    """Handle clear command."""
    init_database()
    
    count = DocumentModel.count()
    DocumentModel.clear_all()
    
    return f"Cleared {count} document(s) from index."

def stats_command() -> str:
    """Handle stats command."""
    init_database()
    
    doc_count = DocumentModel.count()
    chunk_count = DocumentChunkModel.count()
    
    output_lines = [
        "Index Statistics:",
        f"  Total documents: {doc_count}",
        f"  Total chunks: {chunk_count}",
        f"  Average chunks per document: {chunk_count / doc_count if doc_count > 0 else 0:.1f}"
    ]
    
    return '\n'.join(output_lines)
