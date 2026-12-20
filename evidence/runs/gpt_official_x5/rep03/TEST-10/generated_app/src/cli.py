import argparse
import sys
import os
from file_indexer import scan_folder_for_text_files
from embedding_generator import generate_embedding
from embedding_store import initialize_database, store_embedding
from query_handler import handle_query

DB_FILE = 'embeddings.db'


def main():
    parser = argparse.ArgumentParser(description='Text file embedding indexer and query tool')
    subparsers = parser.add_subparsers(dest='command', required=True)

    index_parser = subparsers.add_parser('index', help='Index text files in a folder')
    index_parser.add_argument('folder', type=str, help='Folder path to index')

    query_parser = subparsers.add_parser('query', help='Query indexed text files')
    query_parser.add_argument('query_text', type=str, help='Query text')

    args = parser.parse_args()

    if args.command == 'index':
        folder = args.folder
        if not os.path.isdir(folder):
            print(f'Error: folder "{folder}" does not exist or is not a directory.', file=sys.stderr)
            sys.exit(1)
        initialize_database(DB_FILE)
        count = 0
        for text_file in scan_folder_for_text_files(folder):
            emb = generate_embedding(text_file.content)
            store_embedding(DB_FILE, text_file.path, emb)
            count += 1
        print(f'Indexed {count} text files from "{folder}".')

    elif args.command == 'query':
        query_text = args.query_text
        if not os.path.exists(DB_FILE):
            print(f'Error: database file "{DB_FILE}" not found. Please run index command first.', file=sys.stderr)
            sys.exit(1)
        results = handle_query(DB_FILE, query_text)
        if not results:
            print('No matching files found.')
        else:
            for res in results:
                print(res)
                print('-' * 40)
