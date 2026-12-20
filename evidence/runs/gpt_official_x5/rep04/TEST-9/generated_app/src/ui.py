from typing import Optional
from src.document_manager import DocumentManager
from src.query_processor import QueryProcessor
from src.models import Query
import sys
import os

def run_ui() -> None:
    documents_dir = os.path.join(os.path.dirname(__file__), '..', 'documents')
    db_path = os.path.join(os.path.dirname(__file__), '..', 'documents_index.db')

    print('Initializing Document Manager and Indexer...')
    doc_manager = DocumentManager(documents_dir, db_path)
    doc_manager.index_documents()
    query_processor = QueryProcessor(doc_manager)

    print('Welcome to the Document Query CLI. Type your question or "exit" to quit.')

    try:
        while True:
            user_input = input('> ').strip()
            if user_input.lower() in ('exit', 'quit'):
                print('Exiting. Goodbye!')
                break
            if not user_input:
                continue

            query = Query(text=user_input)
            answer = query_processor.process_query(query)

            if not answer.results:
                print('No results found.')
            else:
                print(f'Results for query: "{query.text}"')
                for idx, result in enumerate(answer.results, 1):
                    print(f'{idx}. {result}')
            print()
    except KeyboardInterrupt:
        print('\nInterrupted. Exiting.')
    finally:
        doc_manager.close()

if __name__ == '__main__':
    run_ui()
