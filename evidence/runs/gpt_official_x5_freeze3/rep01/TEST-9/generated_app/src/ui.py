from src.query_processing import process_query
from src.database import initialize_db
from src.ingestion import ingest_documents
from src.indexing import create_index
import sys


def run_ui():
    initialize_db()

    print('Welcome to the Document Search CLI.')
    print('Commands:')
    print('  ingest <directory_path>  - Ingest text documents from directory')
    print('  index                   - Create index from ingested documents')
    print('  query <your query>      - Search documents')
    print('  exit                    - Exit the program')

    while True:
        try:
            user_input = input('> ').strip()
        except EOFError:
            print('\nExiting.')
            break

        if not user_input:
            continue

        parts = user_input.split(maxsplit=1)
        command = parts[0].lower()

        if command == 'exit':
            print('Goodbye!')
            break

        elif command == 'ingest':
            if len(parts) != 2:
                print('Usage: ingest <directory_path>')
                continue
            directory = parts[1]
            try:
                docs = ingest_documents(directory)
                print(f'Ingested {len(docs)} documents.')
            except Exception as e:
                print(f'Error ingesting documents: {e}')

        elif command == 'index':
            try:
                create_index()
                print('Index created successfully.')
            except Exception as e:
                print(f'Error creating index: {e}')

        elif command == 'query':
            if len(parts) != 2:
                print('Usage: query <your query>')
                continue
            query_text = parts[1]
            try:
                answer = process_query(query_text)
                print('Results:')
                print(answer)
            except Exception as e:
                print(f'Error processing query: {e}')

        else:
            print('Unknown command. Available commands: ingest, index, query, exit.')
