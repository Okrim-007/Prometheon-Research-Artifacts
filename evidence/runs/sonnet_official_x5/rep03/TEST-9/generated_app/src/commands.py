import os
import sys
from src.indexer import index_file, index_directory
from src.query_engine import execute_query
from src.database import get_connection
from src.models import DocumentModel, DocumentChunkModel, QueryModel


def index_command(path, recursive=False):
    if not os.path.exists(path):
        print(f"Error: Path '{path}' does not exist", file=sys.stderr)
        sys.exit(1)
    
    if os.path.isfile(path):
        doc_id = index_file(path)
        if doc_id:
            print(f"Successfully indexed file: {path} (ID: {doc_id})")
        else:
            print(f"Failed to index file: {path}", file=sys.stderr)
    elif os.path.isdir(path):
        count = index_directory(path, recursive)
        print(f"Successfully indexed {count} file(s) from directory: {path}")
    else:
        print(f"Error: '{path}' is neither a file nor a directory", file=sys.stderr)
        sys.exit(1)


def query_command(query_text, limit=10):
    if not query_text.strip():
        print("Error: Query text cannot be empty", file=sys.stderr)
        sys.exit(1)
    
    results = execute_query(query_text, limit)
    
    if not results:
        print("No results found.")
        return
    
    print(f"\nFound {len(results)} result(s):\n")
    for i, result in enumerate(results, 1):
        print(f"{i}. Document: {result['document_path']}")
        print(f"   Score: {result['score']:.4f}")
        print(f"   Chunk: {result['chunk_text'][:200]}..." if len(result['chunk_text']) > 200 else f"   Chunk: {result['chunk_text']}")
        print()


def list_command():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, file_path, file_hash, indexed_at FROM documents ORDER BY indexed_at DESC')
    documents = cursor.fetchall()
    conn.close()
    
    if not documents:
        print("No documents indexed.")
        return
    
    print(f"\nIndexed documents ({len(documents)}):\n")
    for doc in documents:
        doc_id, file_path, file_hash, indexed_at = doc
        print(f"ID: {doc_id}")
        print(f"Path: {file_path}")
        print(f"Hash: {file_hash[:16]}...")
        print(f"Indexed: {indexed_at}")
        print()


def remove_command(doc_id):
    doc_model = DocumentModel()
    doc = doc_model.get_by_id(doc_id)
    
    if not doc:
        print(f"Error: Document with ID {doc_id} not found", file=sys.stderr)
        sys.exit(1)
    
    doc_model.delete(doc_id)
    print(f"Successfully removed document ID {doc_id}: {doc['file_path']}")


def clear_command(confirm=False):
    if not confirm:
        print("Error: Please use --confirm flag to clear all indexed documents", file=sys.stderr)
        sys.exit(1)
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM document_chunks')
    cursor.execute('DELETE FROM documents')
    cursor.execute('DELETE FROM queries')
    conn.commit()
    conn.close()
    
    print("Successfully cleared all indexed documents.")


def stats_command():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT COUNT(*) FROM documents')
    doc_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM document_chunks')
    chunk_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM queries')
    query_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT SUM(file_size) FROM documents')
    total_size = cursor.fetchone()[0] or 0
    
    conn.close()
    
    print("\nIndexing Statistics:\n")
    print(f"Total documents: {doc_count}")
    print(f"Total chunks: {chunk_count}")
    print(f"Total queries: {query_count}")
    print(f"Total indexed size: {total_size:,} bytes ({total_size / (1024*1024):.2f} MB)")
    if doc_count > 0:
        print(f"Average chunks per document: {chunk_count / doc_count:.1f}")
