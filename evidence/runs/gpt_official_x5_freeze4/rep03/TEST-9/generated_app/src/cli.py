import argparse
import sys
from src.persistence import Database
from src.document_manager import DocumentManager
from src.indexer import Indexer
from src.query_processor import QueryProcessor


def main():
    parser = argparse.ArgumentParser(description="Document ingestion and query CLI")
    subparsers = parser.add_subparsers(dest='command', required=True)

    ingest_parser = subparsers.add_parser('ingest', help='Ingest a text document')
    ingest_parser.add_argument('file_path', type=str, help='Path to the text document to ingest')
    ingest_parser.add_argument('--metadata', type=str, help='Optional JSON string metadata')

    query_parser = subparsers.add_parser('query', help='Query the indexed documents')
    query_parser.add_argument('query_text', type=str, help='Query string')

    args = parser.parse_args()

    db = Database()
    doc_manager = DocumentManager(db)
    indexer = Indexer(db, doc_manager)
    query_processor = QueryProcessor(db, indexer, doc_manager)

    if args.command == 'ingest':
        import json
        metadata = None
        if args.metadata:
            try:
                metadata = json.loads(args.metadata)
            except json.JSONDecodeError as e:
                print(f"Invalid metadata JSON: {e}", file=sys.stderr)
                sys.exit(1)
        try:
            document_id = doc_manager.ingest_document(args.file_path, metadata)
            indexer.index_document(document_id)
            print(f"Document ingested and indexed with ID {document_id}")
        except Exception as e:
            print(f"Error ingesting document: {e}", file=sys.stderr)
            sys.exit(1)

    elif args.command == 'query':
        results = query_processor.search(args.query_text)
        if not results:
            print("No documents found matching the query.")
            sys.exit(0)
        print(f"Found {len(results)} documents:")
        for res in results:
            print(f"- ID: {res['document_id']}, Path: {res['path']}, Matches: {res['term_count']}")
            print(f"  Snippet: {res['content_snippet']}")

if __name__ == '__main__':
    main()
