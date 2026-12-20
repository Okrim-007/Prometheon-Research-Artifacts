import sys
import os
from file_scanner import scan_folder_for_text_files
from embedding_generator import generate_embedding_for_text
from index_storage import initialize_index_db, store_embedding
from query_processor import process_query

DB_PATH = 'embedding_index.db'


def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: python cli.py <command> [args]')
        print('Commands:')
        print('  index <folder_path>  - Index all text files in folder')
        print('  query <query_text>   - Query the indexed texts')
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == 'index':
        if len(sys.argv) < 3:
            print('Please provide folder path to index.')
            sys.exit(1)
        folder_path = sys.argv[2]
        if not os.path.isdir(folder_path):
            print(f'Error: Folder path "{folder_path}" does not exist or is not a directory.')
            sys.exit(1)

        print(f'Initializing index database at {DB_PATH}...')
        initialize_index_db(DB_PATH)

        print(f'Scanning folder "{folder_path}" for text files...')
        count = 0
        for text_file in scan_folder_for_text_files(folder_path):
            emb = generate_embedding_for_text(text_file.content)
            store_embedding(DB_PATH, text_file.path, text_file.content, emb)
            count += 1
            print(f'Indexed: {text_file.path}')
        print(f'Total files indexed: {count}')

    elif command == 'query':
        if len(sys.argv) < 3:
            print('Please provide a query string.')
            sys.exit(1)
        query_text = ' '.join(sys.argv[2:])

        if not os.path.isfile(DB_PATH):
            print(f'Error: Index database "{DB_PATH}" not found. Please run indexing first.')
            sys.exit(1)

        print(f'Processing query: "{query_text}"')
        results = process_query(DB_PATH, query_text)

        if not results:
            print('No results found.')
            sys.exit(0)

        print(f'Top {len(results)} results:')
        for i, res in enumerate(results, 1):
            print(f'[{i}] File: {res.file_path} (distance: {res.distance:.4f})')
            snippet = res.content[:200].replace('\n', ' ') + ('...' if len(res.content) > 200 else '')
            print(f'    Snippet: {snippet}')

    else:
        print(f'Unknown command: {command}')
        sys.exit(1)
