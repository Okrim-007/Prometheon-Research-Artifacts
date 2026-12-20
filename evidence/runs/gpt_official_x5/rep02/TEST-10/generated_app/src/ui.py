import sys
from query_processor import process_query

DB_PATH = 'embedding_index.db'


def run_cli():
    print('Local Text Embedding Search CLI')
    print('Type your query and press Enter. Type "exit" or "quit" to stop.')
    qp = process_query(DB_PATH)
    try:
        while True:
            query = input('> ').strip()
            if query.lower() in ('exit', 'quit'):
                break
            if not query:
                continue
            results = qp.process_query(query)
            if not results:
                print('No results found.')
            else:
                print('Top results:')
                for idx, (content, score) in enumerate(results, 1):
                    print(f'{idx}. (score: {score:.4f}) {content}')
    except KeyboardInterrupt:
        print('\nExiting...')
    finally:
        qp.close()

if __name__ == '__main__':
    run_cli()
