import sys
import os
from file_scanner import scan_folder_for_text_files
from embedding_generator import generate_embedding_vector
from sqlite_index import store_embedding
from query_processor import process_query

DB_PATH = 'embedding_index.db'


def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: python cli.py <command> [args]')
        print('Commands:')
        print('  index <folder_path>  - Index all text files in the folder')
        print('  query <text>         - Query the indexed embeddings')
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == 'index':
        if len(sys.argv) < 3:
            print('Error: folder_path argument is required for index command')
            sys.exit(1)
        folder_path = sys.argv[2]
        if not os.path.isdir(folder_path):
            print(f'Error: folder_path "{folder_path}" is not a valid directory')
            sys.exit(1)
        print(f'Indexing text files in folder: {folder_path}')
        count = 0
        for text_file in scan_folder_for_text_files(folder_path):
            embedding = generate_embedding_vector(text_file.content)
            store_embedding(DB_PATH, text_file.path, embedding)
            count += 1
            print(f'Indexed: {text_file.path}')
        print(f'Total files indexed: {count}')

    elif command == 'query':
        if len(sys.argv) < 3:
            print('Error: query text argument is required for query command')
            sys.exit(1)
        query_text = ' '.join(sys.argv[2:])
        results = process_query(DB_PATH, query_text, top_k=5)
        if not results:
            print('No results found.')
            sys.exit(0)
        print('Top results:')
        for i, result in enumerate(results, 1):
            print(f'{i}. {result.path} (similarity: {result.similarity:.4f})')

    else:
        print(f'Unknown command: {command}')
        sys.exit(1)
