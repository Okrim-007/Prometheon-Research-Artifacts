from query_processing import process_query
from storage import load_documents
from models import Document
import sqlite3
import os

DB_PATH = 'metadata.db'


def main():
    print('Welcome to the Document Search CLI')
    print('Loading documents and indexes...')

    if not os.path.exists(DB_PATH):
        print('No database found. Please ingest documents first.')
        return

    while True:
        query_text = input('\nEnter your question (or type "exit" to quit): ').strip()
        if query_text.lower() == 'exit':
            print('Exiting. Goodbye!')
            break

        query = process_query(DB_PATH, query_text)

        if not query.result_document_ids:
            print('No relevant documents found.')
            continue

        print(f'Found {len(query.result_document_ids)} relevant documents:')

        # Load documents
        documents = load_documents()
        doc_map = {doc.id: doc for doc in documents}

        for doc_id in query.result_document_ids:
            doc = doc_map.get(doc_id)
            if doc:
                print(f'---\nTitle: {doc.title}\nPath: {doc.path}\nContent Preview:\n{doc.content[:500]}\n---')
            else:
                print(f'Document with ID {doc_id} not found.')

if __name__ == '__main__':
    main()
