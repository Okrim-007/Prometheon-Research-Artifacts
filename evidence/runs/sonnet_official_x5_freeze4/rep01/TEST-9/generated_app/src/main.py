import argparse
from pathlib import Path
import sys

from src.indexer import index_documents
from src.query_engine import query_documents
from src.index_manager import list_documents, remove_document, clear_index, get_statistics
from src.database import init_database, close_connection
from src.config import DATABASE_PATH, TOP_K_RESULTS

def main():
    parser = argparse.ArgumentParser(description="RAG Document Indexing and Query System")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    index_parser = subparsers.add_parser('index', help='Index documents')
    index_parser.add_argument('files', nargs='+', help='Files to index')
    
    query_parser = subparsers.add_parser('query', help='Query indexed documents')
    query_parser.add_argument('query', help='Query text')
    query_parser.add_argument('--top-k', type=int, default=TOP_K_RESULTS, help='Number of results to return')
    
    list_parser = subparsers.add_parser('list', help='List indexed documents')
    
    remove_parser = subparsers.add_parser('remove', help='Remove a document from index')
    remove_parser.add_argument('file', help='File path to remove')
    
    clear_parser = subparsers.add_parser('clear', help='Clear entire index')
    
    stats_parser = subparsers.add_parser('stats', help='Display index statistics')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        init_database(DATABASE_PATH)
        
        if args.command == 'index':
            file_paths = [Path(f) for f in args.files]
            index_documents(file_paths)
        
        elif args.command == 'query':
            results = query_documents(args.query, args.top_k)
            print(f"\nTop {len(results)} results for query: '{args.query}'\n")
            for i, result in enumerate(results, 1):
                print(f"Result {i} (similarity: {result['similarity']:.4f}):")
                print(f"{result['content'][:200]}...\n")
        
        elif args.command == 'list':
            documents = list_documents()
            if not documents:
                print("No documents indexed.")
            else:
                print(f"\nIndexed documents ({len(documents)}):")
                for doc in documents:
                    print(f"  {doc['file_path']} (indexed: {doc['indexed_at']})")
        
        elif args.command == 'remove':
            if remove_document(args.file):
                print(f"Removed document: {args.file}")
            else:
                print(f"Document not found: {args.file}")
        
        elif args.command == 'clear':
            clear_index()
            print("Index cleared.")
        
        elif args.command == 'stats':
            stats = get_statistics()
            print("\nIndex Statistics:")
            print(f"  Documents: {stats['documents']}")
            print(f"  Chunks: {stats['chunks']}")
            print(f"  Queries: {stats['queries']}")
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    
    finally:
        close_connection()
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
