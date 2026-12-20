import argparse
from ingestion import ingest_documents
from indexing import create_indexes
from querying import answer_query

def main():
    parser = argparse.ArgumentParser(description='Document ingestion, indexing, and querying CLI')
    subparsers = parser.add_subparsers(dest='command', required=True)

    ingest_parser = subparsers.add_parser('ingest', help='Ingest documents from a directory')
    ingest_parser.add_argument('directory', type=str, help='Directory path to ingest documents from')

    index_parser = subparsers.add_parser('index', help='Create indexes from ingested documents')

    query_parser = subparsers.add_parser('query', help='Query the indexed documents')
    query_parser.add_argument('query', type=str, help='Query string')

    args = parser.parse_args()

    if args.command == 'ingest':
        count = ingest_documents(args.directory)
        print(f'Ingested {count} documents from {args.directory}')
    elif args.command == 'index':
        count = create_indexes()
        print(f'Created indexes for {count} documents')
    elif args.command == 'query':
        answer = answer_query(args.query)
        print('Answer:')
        print(answer)

if __name__ == '__main__':
    main()
