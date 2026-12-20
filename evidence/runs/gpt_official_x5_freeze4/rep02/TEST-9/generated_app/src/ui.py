from src.query_processing import process_query
from src.models import Query
import sys

def run_ui():
    db_path = 'index.db'
    print('Welcome to the Document Query Interface.')
    print('Type your question and press Enter. Type "exit" to quit.')
    while True:
        try:
            user_input = input('> ').strip()
        except EOFError:
            print('\nExiting.')
            break
        if user_input.lower() == 'exit':
            print('Goodbye!')
            break
        if not user_input:
            continue
        query = Query(text=user_input)
        answers = process_query(query, db_path)
        if not answers:
            print('No relevant documents found.')
        else:
            for ans in answers[:5]:
                print(f'Document ID: {ans.document_id}, Confidence: {ans.confidence:.3f}')
                print(f'Snippet: {ans.snippet}')
                print('---')

if __name__ == '__main__':
    run_ui()
