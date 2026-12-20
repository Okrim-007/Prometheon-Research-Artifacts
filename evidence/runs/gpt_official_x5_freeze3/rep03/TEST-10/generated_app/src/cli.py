import argparse
import sys
from indexer import run_indexing_flow
from query_handler import run_query_answering_flow


def main() -> None:
    parser = argparse.ArgumentParser(description='Text file embedding indexer and query tool')
    subparsers = parser.add_subparsers(dest='command', required=True)

    index_parser = subparsers.add_parser('index', help='Index text files in a folder')
    index_parser.add_argument('folder', type=str, help='Folder path to scan for text files')
    index_parser.add_argument('db', type=str, help='SQLite database file path')

    query_parser = subparsers.add_parser('query', help='Query the indexed embeddings')
    query_parser.add_argument('db', type=str, help='SQLite database file path')
    query_parser.add_argument('query_text', type=str, help='Query text string')
    query_parser.add_argument('--top_k', type=int, default=5, help='Number of top results to return')

    args = parser.parse_args()

    if args.command == 'index':
        run_indexing_flow(args.folder, args.db)
        print(f"Indexing completed for folder '{args.folder}' into database '{args.db}'.")
    elif args.command == 'query':
        answer = run_query_answering_flow(args.db, args.query_text, args.top_k)
        print("Query results:")
        print(answer)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
