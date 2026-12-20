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
from src.database import close_connection

def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Document indexing and querying system',
        prog='docindex'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    index_parser = subparsers.add_parser('index', help='Index a file or directory')
    index_parser.add_argument('path', help='Path to file or directory')
    index_parser.add_argument('-r', '--recursive', action='store_true', help='Recursively index directories')
    
    query_parser = subparsers.add_parser('query', help='Query indexed documents')
    query_parser.add_argument('query', help='Search query')
    query_parser.add_argument('-k', '--top-k', type=int, default=10, help='Number of results to return')
    
    subparsers.add_parser('list', help='List all indexed documents')
    
    remove_parser = subparsers.add_parser('remove', help='Remove a document from index')
    remove_parser.add_argument('path', help='Path to document to remove')
    
    subparsers.add_parser('clear', help='Clear all indexed documents')
    
    subparsers.add_parser('stats', help='Show index statistics')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 0
    
    try:
        if args.command == 'index':
            result = index_command(args.path, args.recursive)
        elif args.command == 'query':
            result = query_command(args.query, args.top_k)
        elif args.command == 'list':
            result = list_command()
        elif args.command == 'remove':
            result = remove_command(args.path)
        elif args.command == 'clear':
            result = clear_command()
        elif args.command == 'stats':
            result = stats_command()
        else:
            result = f"Unknown command: {args.command}"
        
        print(result)
        return 0
    
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return 1
    
    finally:
        close_connection()

if __name__ == '__main__':
    sys.exit(main())
