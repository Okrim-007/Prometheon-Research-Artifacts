import sys
import argparse
from pathlib import Path

from src.indexer import Indexer
from src.query_engine import QueryEngine
from src.database import init_database


def cmd_index(args):
    """Handle index command."""
    folder_path = args.folder_path
    print(f"Indexing folder: {folder_path}")

    indexer = Indexer()
    try:
        stats = indexer.index_folder(folder_path)
        print(f"\nIndexing complete:")
        print(f"  Documents indexed: {stats['total_documents']}")
        print(f"  Total chunks: {stats['total_chunks']}")
        print(f"  Files processed: {stats['files_processed']}")
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error during indexing: {e}")
        sys.exit(1)


def cmd_query(args):
    """Handle query command."""
    question = args.question
    print(f"Question: {question}\n")

    engine = QueryEngine()
    try:
        result = engine.answer_question(question)

        if result['num_results'] == 0:
            print("No results found. Please index some documents first.")
            return

        print(f"Found {result['num_results']} relevant chunks:\n")
        for i, chunk_result in enumerate(result['results'], 1):
            print(f"Result {i}:")
            print(f"  File: {chunk_result['file_path']}")
            print(f"  Similarity: {chunk_result['similarity']:.4f}")
            print(f"  Content preview: {chunk_result['content'][:200]}...")
            print()

    except Exception as e:
        print(f"Error during query: {e}")
        sys.exit(1)


def main():
    """Main CLI entrypoint."""
    parser = argparse.ArgumentParser(
        description="Local document indexing and question answering system"
    )
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Index command
    index_parser = subparsers.add_parser('index', help='Index a folder of documents')
    index_parser.add_argument('folder_path', type=str, help='Path to folder to index')

    # Query command
    query_parser = subparsers.add_parser('query', help='Query the indexed documents')
    query_parser.add_argument('question', type=str, help='Question to ask')

    args = parser.parse_args()

    if args.command == 'index':
        cmd_index(args)
    elif args.command == 'query':
        cmd_query(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
