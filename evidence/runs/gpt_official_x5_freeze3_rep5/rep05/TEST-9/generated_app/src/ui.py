from src.query_processing import process_query

def run_ui() -> None:
    print('Welcome to the Document Query Interface.')
    print('Type your question or "exit" to quit.')
    while True:
        query = input('> ').strip()
        if query.lower() == 'exit':
            print('Goodbye!')
            break
        if not query:
            continue
        result = process_query(query)
        print(result)

if __name__ == '__main__':
    run_ui()
