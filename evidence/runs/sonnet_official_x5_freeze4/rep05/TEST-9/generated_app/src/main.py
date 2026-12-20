import argparse
import sys
from src.db import init_db
from src.commands import index_command, query_command, list_command, remove_command

def main():
    """Main CLI entrypoint."""
    # Initialize database
    init_db()
    
    # Create parser
    parser = argparse.ArgumentParser(
        description='Document QA - Index and query local documents'
    )
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Index command
    index_parser = subparsers.add_parser('index', help='Index a document')
    index_parser.add_argument('filepath', help='Path to document to index')
    
    # Query command
    query_parser = subparsers.add_parser('query', help='Query indexed documents')
    query_parser.add_argument('query', help='Query text')
    query_parser.add_argument('--limit', type=int, default=5, help='Maximum results to return')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List all indexed documents')
    
    # Remove command
    remove_parser = subparsers.add_parser('remove', help='Remove a document from index')
    remove_parser.add_argument('doc_id', type=int, help='Document ID to remove')
    
    # Parse arguments
    args = parser.parse_args()
    
    # Route to command
    if args.command == 'index':
        index_command(args.filepath)
    elif args.command == 'query':
        query_command(args.query, limit=args.limit)
    elif args.command == 'list':
        list_command()
    elif args.command == 'remove':
        remove_command(args.doc_id)
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == '__main__':
    main()
