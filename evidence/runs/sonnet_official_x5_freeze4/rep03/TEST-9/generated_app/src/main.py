import sys
from src.database import init_database
from src.commands import (
    IndexCommand,
    QueryCommand,
    ListCommand,
    RemoveCommand,
    RebuildCommand,
    StatsCommand
)
from src.config import get_config


def print_usage():
    """Print usage information."""
    usage = """
DocQA - Document Question Answering System

Usage:
  docqa <command> [arguments]

Commands:
  index <path>        Index a file or directory
                      Options: --recursive, -r
  query <text>        Query indexed documents
  list                List all indexed documents
  remove <id>         Remove document from index by ID
  rebuild             Rebuild the entire index
  stats               Show database statistics
  help                Show this help message

Examples:
  docqa index ./docs --recursive
  docqa index myfile.txt
  docqa query "what is the main topic"
  docqa list
  docqa remove 5
  docqa rebuild
  docqa stats
"""
    print(usage)


def main():
    """Main entry point for the CLI application."""
    # Initialize database
    try:
        init_database()
    except Exception as e:
        print(f"Error initializing database: {e}")
        return 1
    
    # Parse command
    if len(sys.argv) < 2:
        print_usage()
        return 1
    
    command = sys.argv[1].lower()
    args = sys.argv[2:]
    
    # Command dispatch
    commands = {
        'index': IndexCommand(),
        'query': QueryCommand(),
        'list': ListCommand(),
        'remove': RemoveCommand(),
        'rebuild': RebuildCommand(),
        'stats': StatsCommand()
    }
    
    if command == 'help' or command == '--help' or command == '-h':
        print_usage()
        return 0
    
    if command not in commands:
        print(f"Unknown command: {command}")
        print_usage()
        return 1
    
    # Execute command
    try:
        return commands[command].execute(args)
    except Exception as e:
        print(f"Error executing command: {e}")
        return 1


if __name__ == '__main__':
    sys.exit(main())
