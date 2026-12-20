import argparse
import sys
import os
from file_indexer import scan_folder_for_text_files, read_text_file
from embedding_generator import generate_embedding
from sqlite_index import initialize_database, store_embedding
from query_processor import process_query

DB_PATH = 'embeddings.db'


def main() -> None:
    parser = argparse.ArgumentParser(description='Text file embedding indexer and query tool.')
    subparsers = parser.add_subparsers(dest='command', required=True)

    index_parser = subparsers.add_parser('index', help='Index text files in a folder')
    index_parser.add_argument('folder', type=str, help='Folder path to scan for text files')

    query_parser = subparsers.add_parser('query', help='Query the indexed embeddings')
    query_parser.add_argument('query_text', type=str, help='Query text string')
    query_parser.add_argument('--top_k', type=int, default=5, help='Number of top results to return')

    args = parser.parse_args()

    if args.command == 'index':
        folder = args.folder
        if not os.path.isdir(folder):
            print(f'Error: Folder "{folder}" does not exist or is not a directory.', file=sys.stderr)
            sys.exit(1)

        print(f'Initializing database at {DB_PATH}...')
        initialize_database(DB_PATH)

        print(f'Scanning folder "{folder}" for text files...')
        text_files = scan_folder_for_text_files(folder)
        if not text_files:
            print('No text files found to index.')
            sys.exit(0)

        print(f'Found {len(text_files)} text files. Indexing...')
        for file_path in text_files:
            content = read_text_file(file_path)
            # For simplicity, index whole file content as one snippet
            embedding = generate_embedding(content)
            store_embedding(DB_PATH, file_path, content, embedding)
            print(f'Indexed file: {file_path}')

        print('Indexing completed.')

    elif args.command == 'query':
        query_text = args.query_text
        top_k = args.top_k

        if not os.path.isfile(DB_PATH):
            print(f'Error: Database file "{DB_PATH}" not found. Please run indexing first.', file=sys.stderr)
            sys.exit(1)

        print(f'Processing query: "{query_text}"')
        results = process_query(DB_PATH, query_text, top_k=top_k)

        if not results:
            print('No results found.')
            sys.exit(0)

        print(f'Top {len(results)} results:')
        for i, (file_path, snippet, score) in enumerate(results, 1):
            print(f'{i}. File: {file_path} (score: {score:.4f})')
            snippet_preview = snippet[:200].replace('\n', ' ') + ('...' if len(snippet) > 200 else '')
            print(f'   Snippet preview: {snippet_preview}')

if __name__ == '__main__':
    main()
