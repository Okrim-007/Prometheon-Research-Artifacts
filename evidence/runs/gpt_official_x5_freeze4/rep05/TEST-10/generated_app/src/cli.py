import argparse
import os
from file_indexer import scan_folder, read_and_chunk_file
from embedding_generator import generate_embedding
from sqlite_index import initialize_database, store_embedding
from query_processor import process_query

DB_PATH = 'embeddings.db'


def main() -> None:
    parser = argparse.ArgumentParser(description='Text file indexing and query system.')
    subparsers = parser.add_subparsers(dest='command', required=True)

    index_parser = subparsers.add_parser('index', help='Index text files in a folder')
    index_parser.add_argument('folder', type=str, help='Folder path to index')

    query_parser = subparsers.add_parser('query', help='Query the indexed data')
    query_parser.add_argument('query_text', type=str, help='Query text')

    args = parser.parse_args()

    if args.command == 'index':
        folder = args.folder
        if not os.path.isdir(folder):
            print(f"Error: Folder '{folder}' does not exist or is not a directory.")
            return

        print(f"Initializing database at {DB_PATH}...")
        initialize_database(DB_PATH)

        print(f"Scanning folder '{folder}' for text files...")
        files = scan_folder(folder)
        print(f"Found {len(files)} text files.")

        for file_path in files:
            print(f"Indexing file: {file_path}")
            chunks = read_and_chunk_file(file_path)
            for chunk_text, start, end in chunks:
                embedding = generate_embedding(chunk_text)
                store_embedding(DB_PATH, file_path, start, end, chunk_text, embedding)
        print("Indexing complete.")

    elif args.command == 'query':
        query_text = args.query_text
        if not os.path.isfile(DB_PATH):
            print(f"Error: Database file '{DB_PATH}' not found. Please run 'index' command first.")
            return

        print(f"Processing query: {query_text}")
        answer = process_query(DB_PATH, query_text)
        print(answer)


if __name__ == "__main__":
    main()
