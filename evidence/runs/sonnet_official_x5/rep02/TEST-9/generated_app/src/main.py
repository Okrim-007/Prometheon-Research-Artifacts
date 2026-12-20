"""CLI entrypoint for the document QA application."""
import sys
import argparse

from src.config import Config
from src.commands import (
    IndexCommand,
    QueryCommand,
    ListCommand,
    RemoveCommand,
    RebuildCommand,
    StatsCommand
)


def main():
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(
        description='Document QA - Index and query documents using keyword search'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Index command
    index_parser = subparsers.add_parser('index', help='Index a file or directory')
    index_parser.add_argument('path', help='Path to file or directory')
    index_parser.add_argument('-r', '--recursive', action='store_true',
                            help='Recursively index subdirectories')
    
    # Query command
    query_parser = subparsers.add_parser('query', help='Search indexed documents')
    query_parser.add_argument('query', help='Search query')
    query_parser.add_argument('-n', '--max-results', type=int, default=10,
                            help='Maximum number of results (default: 10)')
    
    # List command
    subparsers.add_parser('list', help='List all indexed documents')
    
    # Remove command
    remove_parser = subparsers.add_parser('remove', help='Remove a document from index')
    remove_parser.add_argument('doc_id', type=int, help='Document ID to remove')
    
    # Rebuild command
    subparsers.add_parser('rebuild', help='Rebuild the entire index')
    
    # Stats command
    subparsers.add_parser('stats', help='Display index statistics')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # Initialize configuration
    config = Config()
    
    # Execute command
    try:
        if args.command == 'index':
            cmd = IndexCommand(config)
            cmd.execute(args.path, args.recursive)
        
        elif args.command == 'query':
            cmd = QueryCommand(config)
            cmd.execute(args.query, args.max_results)
        
        elif args.command == 'list':
            cmd = ListCommand(config)
            cmd.execute()
        
        elif args.command == 'remove':
            cmd = RemoveCommand(config)
            cmd.execute(args.doc_id)
        
        elif args.command == 'rebuild':
            cmd = RebuildCommand(config)
            cmd.execute()
        
        elif args.command == 'stats':
            cmd = StatsCommand(config)
            cmd.execute()
        
        else:
            print(f"Unknown command: {args.command}")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\nOperation cancelled")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
