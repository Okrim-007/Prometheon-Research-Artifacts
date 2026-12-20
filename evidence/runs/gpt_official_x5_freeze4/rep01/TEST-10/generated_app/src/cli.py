import argparse
import os
from file_scanner import scan_folder_for_text_files
from text_splitter import split_text_into_segments
from embedding_generator import generate_embedding
from database import initialize_database, store_embedding
from query_processor import process_query

def main() -> None:
    parser = argparse.ArgumentParser(description='Text embedding indexer and query tool')
    parser.add_argument('--index', type=str, help='Folder path to index text files')
    parser.add_argument('--db', type=str, default='embeddings.db', help='SQLite database file path')
    parser.add_argument('--query', type=str, help='Query string to search embeddings')
    args = parser.parse_args()

    if args.index:
        folder = args.index
        if not os.path.isdir(folder):
            print(f'Error: folder "{folder}" does not exist or is not a directory.')
            return
        initialize_database(args.db)
        text_files = scan_folder_for_text_files(folder)
        count = 0
        for tf in text_files:
            segments = split_text_into_segments(tf.content)
            for seg in segments:
                emb = generate_embedding(seg)
                store_embedding(args.db, seg, emb)
                count += 1
        print(f'Indexed {count} text segments from folder "{folder}" into database "{args.db}".')

    if args.query:
        if not os.path.isfile(args.db):
            print(f'Error: database file "{args.db}" does not exist. Please index first.')
            return
        answer = process_query(args.db, args.query)
        print('Answer:')
        print(answer)

if __name__ == "__main__":
    main()
