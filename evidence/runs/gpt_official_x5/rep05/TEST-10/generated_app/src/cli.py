import sys
import os
from file_scanner import scan_folder_for_text_files
from embedding_generator import generate_embedding_vector
from index_storage import store_embedding
from query_processor import process_query

DB_PATH = 'embedding_index.db'


def main():
    print('Welcome to the Text File Embedding Search CLI')
    print('Commands:')
    print('  index <folder_path>  - Scan folder and index text files')
    print('  query <text>         - Query indexed files')
    print('  exit                 - Exit the program')

    text_files = []

    while True:
        try:
            command = input('> ').strip()
        except EOFError:
            break
        if not command:
            continue
        if command == 'exit':
            break
        parts = command.split(' ', 1)
        cmd = parts[0].lower()

        if cmd == 'index':
            if len(parts) != 2:
                print('Usage: index <folder_path>')
                continue
            folder_path = parts[1]
            if not os.path.isdir(folder_path):
                print(f'Error: Folder not found: {folder_path}')
                continue
            print(f'Scanning folder: {folder_path}')
            text_files = scan_folder_for_text_files(folder_path)
            print(f'Found {len(text_files)} text files. Indexing...')
            for tf in text_files:
                embedding = generate_embedding_vector(tf.content)
                store_embedding(DB_PATH, tf.path, embedding)
            print('Indexing complete.')

        elif cmd == 'query':
            if len(parts) != 2:
                print('Usage: query <text>')
                continue
            if not text_files:
                print('No indexed files found. Please run index command first.')
                continue
            query_text = parts[1]
            answer, sources = process_query(DB_PATH, query_text, text_files)
            print('\nAnswer:')
            print(answer)
            print('\nSources:')
            for src in sources:
                print(f' - {src}')

        else:
            print('Unknown command. Available commands: index, query, exit')

if __name__ == '__main__':
    main()
