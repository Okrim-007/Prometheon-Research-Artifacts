import argparse
import sys
from src.document_manager import ingest_documents, list_documents, get_document_content
from src.index_manager import initialize_index_db, index_document
from src.query_processor import process_query


def main() -> None:
    parser = argparse.ArgumentParser(description='Document ingestion and query CLI')
    subparsers = parser.add_subparsers(dest='command', required=True)

    ingest_parser = subparsers.add_parser('ingest', help='Ingest documents from a directory')
    ingest_parser.add_argument('source_dir', help='Source directory containing text files')

    list_parser = subparsers.add_parser('list', help='List ingested documents')

    show_parser = subparsers.add_parser('show', help='Show content of a document')
    show_parser.add_argument('filename', help='Document filename to show')

    query_parser = subparsers.add_parser('query', help='Query indexed documents')
    query_parser.add_argument('query', help='Query string')

    args = parser.parse_args()

    initialize_index_db()

    if args.command == 'ingest':
        ingest_documents(args.source_dir)
        # Index all ingested documents
        for filename in list_documents():
            content = get_document_content(filename)
            if content is not None:
                index_document(filename, content)
        print(f'Ingested and indexed documents from {args.source_dir}')

    elif args.command == 'list':
        docs = list_documents()
        if docs:
            print('Documents:')
            for d in docs:
                print(f'- {d}')
        else:
            print('No documents ingested yet.')

    elif args.command == 'show':
        content = get_document_content(args.filename)
        if content is None:
            print(f'Document "{args.filename}" not found.')
            sys.exit(1)
        print(content)

    elif args.command == 'query':
        answer = process_query(args.query)
        if answer is None:
            print('No matching documents found for the query.')
        else:
            print('Query results:')
            print(answer)
