import argparse
import sys
from src.db import init_db
from src.commands import index_command, query_command, list_command, remove_command

def main():
    """Main entry point for the document QA CLI."""
    init_db()
    
    parser = argparse.ArgumentParser(
        description='Document QA System - Index and query local documents',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    index_parser = subparsers.add_parser('index', help='Index a document or directory')
    index_parser.add_argument('file', help='Path to file or directory to index')
    
    query_parser = subparsers.add_parser('query', help='Query indexed documents')
    query_parser.add_argument('query', help='Search query text')
    query_parser.add_argument('-k', '--top-k', type=int, default=5, help='Number of results to return (default: 5)')
    
    list_parser = subparsers.add_parser('list', help='List all indexed documents')
    
    remove_parser = subparsers.add_parser('remove', help='Remove a document from the index')
    remove_parser.add_argument('id', type=int, help='Document ID to remove')
    
    if len(sys.argv) == 1:
        parser.print_help()
        return
    
    args = parser.parse_args()
    
    if args.command == 'index':
        index_command(args)
    elif args.command == 'query':
        query_command(args)
    elif args.command == 'list':
        list_command(args)
    elif args.command == 'remove':
        remove_command(args)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
