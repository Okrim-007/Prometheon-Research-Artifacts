import sys
import argparse
from src.commands import CommandHandler
from src.config import Config


def main():
    """Main entry point for the document QA CLI application."""
    parser = argparse.ArgumentParser(
        description='Document QA - Index and search local documents'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Index file command
    index_file_parser = subparsers.add_parser('index-file', help='Index a single file')
    index_file_parser.add_argument('file_path', help='Path to the file to index')
    
    # Index directory command
    index_dir_parser = subparsers.add_parser('index-dir', help='Index a directory')
    index_dir_parser.add_argument('directory_path', help='Path to the directory to index')
    index_dir_parser.add_argument('--no-recursive', action='store_true',
                                   help='Do not index subdirectories')
    
    # Search command
    search_parser = subparsers.add_parser('search', help='Search indexed documents')
    search_parser.add_argument('query', help='Search query')
    
    # List documents command
    subparsers.add_parser('list', help='List all indexed documents')
    
    # Remove document command
    remove_parser = subparsers.add_parser('remove', help='Remove a document from index')
    remove_parser.add_argument('file_path', help='Path to the file to remove')
    
    # Statistics command
    subparsers.add_parser('stats', help='Show index statistics')
    
    # Rebuild index command
    subparsers.add_parser('rebuild', help='Rebuild the entire index')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    handler = CommandHandler()
    
    try:
        if args.command == 'index-file':
            result = handler.index_file(args.file_path)
        elif args.command == 'index-dir':
            recursive = not args.no_recursive
            result = handler.index_directory(args.directory_path, recursive)
        elif args.command == 'search':
            result = handler.search(args.query)
        elif args.command == 'list':
            result = handler.list_documents()
        elif args.command == 'remove':
            result = handler.remove_document(args.file_path)
        elif args.command == 'stats':
            result = handler.show_statistics()
        elif args.command == 'rebuild':
            result = handler.rebuild_index()
        else:
            result = "Unknown command"
        
        print(result)
    
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
