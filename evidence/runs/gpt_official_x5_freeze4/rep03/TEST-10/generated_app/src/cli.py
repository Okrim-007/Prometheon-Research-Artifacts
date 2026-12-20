import sys
import os
from file_scanner import scan_folder_for_text_files
from embedding_generator import generate_embedding_for_text
from index_storage import store_embedding
from query_processor import process_query

DB_PATH = 'embedding_index.db'


def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: python cli.py <command> [args]')
        print('Commands:')
        print('  index <folder_path>  - Index all text files in folder')
        print('  query <query_text>   - Query the index')
        return

    command = sys.argv[1].lower()

    if command == 'index':
        if len(sys.argv) < 3:
            print('Please provide folder path to index.')
            return
        folder_path = sys.argv[2]
        if not os.path.isdir(folder_path):
            print(f'Folder not found: {folder_path}')
            return
        text_files = scan_folder_for_text_files(folder_path)
        print(f'Indexing {len(text_files)} text files...')
        for tf in text_files:
            embedding = generate_embedding_for_text(tf.content)
            store_embedding(DB_PATH, tf.path, embedding)
        print('Indexing completed.')

    elif command == 'query':
        if len(sys.argv) < 3:
            print('Please provide query text.')
            return
        query_text = ' '.join(sys.argv[2:])
        results = process_query(DB_PATH, query_text)
        if not results:
            print('No results found.')
            return
        print('Top results:')
        for res in results:
            print(f'Reference: {res.reference}, Similarity: {res.similarity:.4f}')

    else:
        print(f'Unknown command: {command}')


if __name__ == '__main__':
    main()
