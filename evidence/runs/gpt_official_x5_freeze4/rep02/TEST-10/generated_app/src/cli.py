import argparse
from indexer import run_indexing_flow
from query_handler import run_query_answering_flow


def main() -> None:
    parser = argparse.ArgumentParser(description='Text File Embedding Indexer and Query Tool')
    subparsers = parser.add_subparsers(dest='command', required=True)

    index_parser = subparsers.add_parser('index', help='Index text files in a folder')
    index_parser.add_argument('folder', type=str, help='Folder path to scan for text files')
    index_parser.add_argument('database', type=str, help='SQLite database file path')

    query_parser = subparsers.add_parser('query', help='Query the indexed embeddings')
    query_parser.add_argument('database', type=str, help='SQLite database file path')
    query_parser.add_argument('query_text', type=str, help='Query text string')
    query_parser.add_argument('--top_k', type=int, default=3, help='Number of top results to return')

    args = parser.parse_args()

    if args.command == 'index':
        run_indexing_flow(args.folder, args.database)
        print(f'Indexing completed for folder: {args.folder}')
    elif args.command == 'query':
        results = run_query_answering_flow(args.database, args.query_text, args.top_k)
        if not results:
            print('No results found.')
        else:
            print(f'Top {len(results)} results:')
            for i, (file_path, content, distance) in enumerate(results, 1):
                print(f'[{i}] File: {file_path} (distance: {distance:.4f})')
                snippet = content[:200].replace('\n', ' ') + ('...' if len(content) > 200 else '')
                print(f'    Snippet: {snippet}')

if __name__ == '__main__':
    main()
