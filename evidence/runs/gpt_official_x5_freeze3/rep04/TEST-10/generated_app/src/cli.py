import sys
import os
from file_indexer import scan_folder, read_text_file, split_text_into_chunks
from embedding_generator import generate_embedding
from embedding_store import initialize_database, store_embedding
from query_processor import process_query

DB_PATH = 'embeddings.db'


def main() -> None:
    print('Welcome to the Text Embedding Search CLI')
    initialize_database(DB_PATH)

    while True:
        print('\nOptions:')
        print('1. Index a folder')
        print('2. Query')
        print('3. Exit')
        choice = input('Enter choice (1/2/3): ').strip()

        if choice == '1':
            folder = input('Enter folder path to index: ').strip()
            if not os.path.isdir(folder):
                print('Invalid folder path.')
                continue
            print(f'Scanning folder: {folder}')
            files = scan_folder(folder)
            total_chunks = 0
            for file_path in files:
                text = read_text_file(file_path)
                chunks = split_text_into_chunks(text)
                for idx, chunk in enumerate(chunks):
                    embedding = generate_embedding(chunk)
                    store_embedding(DB_PATH, file_path, idx, chunk, embedding)
                    total_chunks += 1
            print(f'Indexed {len(files)} files with {total_chunks} chunks.')

        elif choice == '2':
            query = input('Enter your query: ').strip()
            if not query:
                print('Empty query.')
                continue
            results = process_query(DB_PATH, query)
            if not results:
                print('No results found.')
                continue
            print(f'Top {len(results)} results:')
            for i, (file_path, chunk_index, chunk_text, score) in enumerate(results, 1):
                print(f'[{i}] File: {file_path} (chunk {chunk_index}), Score: {score:.4f}')
                snippet = chunk_text.replace('\n', ' ')[:200]
                print(f'    {snippet}...')

        elif choice == '3':
            print('Exiting.')
            break

        else:
            print('Invalid choice. Please enter 1, 2, or 3.')


if __name__ == '__main__':
    main()
