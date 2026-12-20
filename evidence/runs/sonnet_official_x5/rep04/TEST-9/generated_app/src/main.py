import argparse
import sys
from src.commands import index_command, query_command, list_command


def main():
    """Main CLI entrypoint."""
    parser = argparse.ArgumentParser(
        description="Document Q&A System - Index and query text documents"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    index_parser = subparsers.add_parser('index', help='Index documents')
    index_parser.add_argument(
        'paths',
        nargs='+',
        help='File or directory paths to index'
    )
    
    query_parser = subparsers.add_parser('query', help='Query indexed documents')
    query_parser.add_argument(
        'query',
        help='Query text'
    )
    
    list_parser = subparsers.add_parser('list', help='List indexed documents')
    
    args = parser.parse_args()
    
    if args.command == 'index':
        index_command(args.paths)
    elif args.command == 'query':
        query_command(args.query)
    elif args.command == 'list':
        list_command()
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
