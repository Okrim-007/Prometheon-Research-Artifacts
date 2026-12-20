import argparse
import sys
from src.commands import (
    index_command,
    query_command,
    list_command,
    remove_command,
    clear_command,
    stats_command
)
from src.database import init_database


def main():
    init_database()
    
    parser = argparse.ArgumentParser(
        description='Document indexing and querying system',
        prog='docindex'
    )
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Index command
    index_parser = subparsers.add_parser('index', help='Index a file or directory')
    index_parser.add_argument('path', help='Path to file or directory to index')
    index_parser.add_argument('--recursive', '-r', action='store_true', help='Recursively index directories')
    
    # Query command
    query_parser = subparsers.add_parser('query', help='Query indexed documents')
    query_parser.add_argument('query_text', help='Query text to search for')
    query_parser.add_argument('--limit', '-l', type=int, default=10, help='Maximum number of results')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List all indexed documents')
    
    # Remove command
    remove_parser = subparsers.add_parser('remove', help='Remove a document from index')
    remove_parser.add_argument('doc_id', type=int, help='Document ID to remove')
    
    # Clear command
    clear_parser = subparsers.add_parser('clear', help='Clear all indexed documents')
    clear_parser.add_argument('--confirm', action='store_true', help='Confirm clearing all data')
    
    # Stats command
    stats_parser = subparsers.add_parser('stats', help='Show indexing statistics')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        if args.command == 'index':
            index_command(args.path, args.recursive)
        elif args.command == 'query':
            query_command(args.query_text, args.limit)
        elif args.command == 'list':
            list_command()
        elif args.command == 'remove':
            remove_command(args.doc_id)
        elif args.command == 'clear':
            clear_command(args.confirm)
        elif args.command == 'stats':
            stats_command()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
