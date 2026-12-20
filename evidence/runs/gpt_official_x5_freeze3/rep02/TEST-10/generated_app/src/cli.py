import argparse
from indexer import run_indexing_flow
from query_handler import run_query_flow


def main() -> None:
    parser = argparse.ArgumentParser(description='Text file embedding indexer and query tool.')
    subparsers = parser.add_subparsers(dest='command', required=True)

    index_parser = subparsers.add_parser('index', help='Index text files in a folder')
    index_parser.add_argument('folder', type=str, help='Folder path to scan for text files')
    index_parser.add_argument('db', type=str, help='SQLite database file path to store embeddings')

    query_parser = subparsers.add_parser('query', help='Query the embedding index')
    query_parser.add_argument('db', type=str, help='SQLite database file path to query')
    query_parser.add_argument('query_text', type=str, help='Query text string')
    query_parser.add_argument('--top_k', type=int, default=5, help='Number of top results to return')

    args = parser.parse_args()

    if args.command == 'index':
        run_indexing_flow(args.folder, args.db)
        print(f'Indexing completed for folder: {args.folder}')
    elif args.command == 'query':
        results = run_query_flow(args.db, args.query_text, args.top_k)
        if not results:
            print('No results found.')
            return
        print(f'Top {len(results)} results:')
        for i, (file_path, chunk_index, chunk_text, score) in enumerate(results, 1):
            print(f'[{i}] File: {file_path} Chunk: {chunk_index} Similarity: {score:.4f}')
            print(chunk_text)
            print('-' * 40)
